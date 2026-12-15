# anulum/fusion-equilibrium-challenge

## Resumen

`anulum/fusion-equilibrium-challenge` es el paquete de pesos de la entrada de Anulum al Fusion Equilibrium Challenge (NeurIPS 2026, competición Codabench 17739, organizada por Sophelio). No es un modelo de lenguaje, sino un conjunto de redes neuronales especializadas y cabezas de árboles de gradiente boosting entrenadas para reconstruir el equilibrio de plasma en un tokamak: predicen el mapa de flujo polar ψ(R, Z) sobre una rejilla de 65 × 65, junto con q95 y βN, a partir de corrientes de bobina, la corriente de plasma I_p y perfiles de dispersión Thomson, sin usar sondas magnéticas ni bucles de flujo.

El paquete combina 69 perceptrones multicapa (anchura 512, profundidad 4) que predicen 64 coordenadas principales del mapa de flujo y cabezas auxiliares de geometría, 8 redes dedicadas a q95 y βN, 8 redes para las posiciones de los dos puntos X y 4 cabezas de árboles para inductancia interna, radio del eje, elongación y radio del punto X inferior. Todo se implementa en JAX y el repositorio ocupa 0,8 GB.

Su relevancia radica en que aborda la reconstrucción de equilibrio sin diagnóstico magnético, un escenario de interés para futuros reactores donde las sondas magnéticas pueden ser inviables. En el pliegue público de DIII-D obtiene un Composite S de 0,996359, mientras que en MAST (zero-shot, sin modelo entrenado, mediante reconstrucción física en el código) cae a 0,714450.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de 69 MLP (anchura 512, profundidad 4) + 8 redes para q95/βN + 8 redes para puntos X + 4 cabezas de gradient-boosted trees; base de componentes principales de 128 direcciones (45 retenidas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada por frame de disparo) |
| Tipos de cuantizacion | no disponible (pesos en formato propio del repositorio, con tablas de hojas exactas para los árboles) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | Ficheros propios del repositorio (`models/H69/`, `models/joint8/`, `models/static8/`, `models/trees/`, `models/flux_basis.npz`) con verificación SHA-256 en `WEIGHTS.sha256`; no son safetensors ni GGUF |

## Arquitectura y entrenamiento

La entrada es un ensemble heterogéneo orientado a una tarea de regresión científica. Los 69 MLP de `models/H69/` predicen 64 coordenadas principales del mapa de flujo (sobre una base de 128 direcciones, de las que se conservan 45) y cabezas auxiliares de geometría con readouts de geometría reajustados por ridge. Los conjuntos `joint8` y `static8` se especializan en q95/βN y en las dos posiciones de punto X respectivamente, y `models/trees/` aporta cuatro cabezas de gradient-boosted trees con tablas de hojas exactas para inductancia interna, radio del eje, elongación y radio del punto X inferior. Un paso de "map-finishing" edita el mapa del ensemble para que la lectura del organizador devuelva el eje, la frontera, la forma y los puntos X predichos.

El entrenamiento usa la release etiquetada de DIII-D de los organizadores (7041 disparos, CC BY 4.0), incluyendo disparos de validación y holdout previamente expuestos según la procedencia de datos declarada. Una red de cada familia se ajusta con la receta completa en 4,7–5,4 minutos en una NVIDIA GTX 1060; el autor extrapola unas siete horas para las 85 redes. No se declara número de tokens ni uso de RLHF/DPO (no aplica). El paquete reproduce bit a bit el pliegue público de DIII-D en el host de compilación (dos Xeon); el pliegue de MAST se reprodujo bit a bit con una versión anterior (`package_v2`) y no se ha vuelto a ejecutar completo con el paquete actual. MAST no tiene modelo entrenado: es una reconstrucción física en el código del repositorio.

## Capacidades

- Reconstrucción del mapa de flujo polar ψ(R, Z) en rejilla de 65 × 65 a partir de corrientes de bobina, I_p y perfiles Thomson.
- Predicción de q95 y βN.
- Predicción de geometría: eje magnético, frontera (LCFS), elongación, inductancia interna y posiciones de los dos puntos X.
- Funcionamiento sin sondas magnéticas ni bucles de flujo.
- Evaluación zero-shot en MAST mediante reconstrucción física (sin pesos entrenados para esa máquina).
- Inferencia por lotes sobre directorios de ficheros de disparo mediante `infer.py`.
- Verificación de integridad de pesos con SHA-256.
- No soporta tool calling, agentes, multilingüismo ni modos de razonamiento: no es un modelo generativo.

## Casos de uso

- Estudio y reproducción de la entrada de Anulum al challenge: descargar pesos con `fetch_weights.py` (revisión fijada en `WEIGHTS.json` con comprobación de checksums) y ejecutar `infer.py` sobre los disparos públicos para replicar los resultados declarados.
- Línea base para reconstrucción de equilibrio en DIII-D: usar el ensemble como referencia para comparar métodos que sustituyan sondas magnéticas por entradas de actuadores y cinética.
- Investigación en reconstrucción sin diagnóstico magnético: evaluar cuánto se degrada la reconstrucción al eliminar sondas y bucles de flujo, con métricas de R² de mapa de flujo, q95/βN y distancia de frontera.
- Análisis de transferencia entre máquinas: emplear la evaluación zero-shot en MAST para estudiar la brecha de dominio entre tokamaks (Composite S de 0,714450 frente a 0,996359 en DIII-D).
- Docencia y formación en machine learning científico: el paquete permite inspeccionar un pipeline completo (PCA sobre mapas de flujo, ensembles de MLP, cabezas de árboles con hojas exactas) con coste de entrenamiento bajo (minutos por red en GTX 1060).
- Auditoría de métricas de competición: el paso de map-finishing y las métricas declaradas permiten verificar cómo se calculan Composite S, R² de mapa de flujo, R² de q95/βN, D_LCFS y consistencia geométrica.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en los pliegues públicos de test del challenge:

| Metrica | DIII-D (874 disparos) | MAST zero-shot (1206 disparos) |
|---|---|---|
| Composite S | 0,996359 | 0,714450 |
| Flux-map R² | 0,999883 | 0,979450 |
| q95 and βN R² | 0,998005 | 0,330685 |
| D_LCFS (menor es mejor) | 0,008180 | 0,191791 |
| Consistencia geométrica | 0,987704 | 0,226646 |

La entrada cerró la fase de desarrollo en 11.ª posición en DIII-D. La fase final a ciegas se envió el 19 de octubre de 2026 con estos mismos pesos; las puntuaciones se publican al cerrar la final (26 de octubre de 2026).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,8 GB, por lo que la inferencia cabe holgadamente en GPU de consumo.
- Entrenamiento declarado: una red de cada familia se ajusta en 4,7–5,4 minutos en una NVIDIA GTX 1060; unas siete horas estimadas para las 85 redes.
- GPU recomendadas: no se especifican; el entrenamiento se validó en GTX 1060 y la reproducción bit a bit en un host con dos Xeon (CPU).
- Cabe en GPU de consumo: sí, según el dato de entrenamiento en GTX 1060; no se detallan requisitos de VRAM para inferencia.
- Opciones de despliegue: JAX; `fetch_weights.py` para descarga y verificación, `infer.py` para inferencia sobre directorios de disparos. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles. Las comprobaciones entre CPU distintas usan tolerancias numéricas.

## Comparativa con modelos similares

No se han proporcionado datos de otros modelos comparables en la información disponible. La comparativa natural sería frente a otras entradas del Fusion Equilibrium Challenge (Codabench 17739), pero no se dispone de sus métricas en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anulum/fusion-equilibrium-challenge | no disponible | no aplica | Composite S 0,996359 (DIII-D), 0,714450 (MAST) | AGPL-3.0 | Hugging Face + GitHub |
| Otras entradas del challenge | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No apto para control de plasma ni para ningún uso relacionado con la seguridad.
- Las redes están ajustadas al conjunto de bobinas, rejilla y diagnósticos de DIII-D y no transfieren a otras máquinas; el uso previsto se limita a DIII-D.
- El error residual se concentra cerca de los puntos X y en frames donde los canales Thomson no reportan nada (final de descarga, plasmas pequeños).
- La puntuación de MAST describe el rendimiento de esta reconstrucción concreta; la ausencia de modelado de corrientes de vasija y otras restricciones del modelo de máquina son hipótesis, no causas aisladas de forma independiente.
- El pipeline v12 desplegado no usa validación offline de etiquetas de equilibrio de MAST.
- Los ficheros no son utilizables por sí solos: requieren `fetch_weights.py` e `infer.py` del repositorio de GitHub y la revisión fijada en `WEIGHTS.json`.
- La reproducción bit a bit del pliegue de MAST no se ha vuelto a ejecutar completa con el paquete actual (solo con `package_v2`).
- Licencia AGPL-3.0: impone obligaciones de copyleft y de puesta a disposición del código fuente modificado en servicios en red; conviene revisarla antes de cualquier uso comercial o integración en producto.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) y corresponden a la fase de desarrollo; los de la fase final aún no se han publicado.

## Enlaces

- Hugging Face: https://huggingface.co/anulum/fusion-equilibrium-challenge
- Código, entornos y entrypoints: https://github.com/anulum/fusion-equilibrium-challenge
- Estudio, registro de experimentos y coste: https://anulum.github.io/fusion-equilibrium-challenge/
- Cita (Zenodo): https://doi.org/10.5281/zenodo.23480092
- Competición (Codabench 17739): https://www.codabench.org/competitions/17739/
- Sitio del challenge: https://fusion-equilibrium-challenge.sophelio.io/
- Organizador (Sophelio): https://github.com/Sophelio
- Dataset: https://huggingface.co/datasets/Sophelio/fusion-equilibrium-challenge
- Procedencia de datos: https://github.com/anulum/fusion-equilibrium-challenge/blob/main/DATA_PROVENANCE.md
