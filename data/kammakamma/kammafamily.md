# kammakamma/KammaFamily

## Resumen
KammaFamily, publicado como `KAMMA-FAM-01` por el usuario kammakamma, es un modelo de clasificación tabular en PyTorch que asigna asteroides a una familia colisional o al fondo de cinturón. No es un modelo de lenguaje: procesa elementos propios sintéticos de AstDyS-2 para predecir una de 27 clases (25 familias principales, "otra familia" y "fondo"). La versión 1.1 reclama 86,9 % de acuerdo con la lista editorial de AstDyS-2 sobre un conjunto de prueba de 230.522 asteroides, frente a 84,6 % en la v1.0.

Sigue el cual solo imita la lista existente a partir de los mismos elementos propios. Las discrepancias con alta confianza son candidatos a revisión, no miembros nuevos de familia. Se distribuye con licencia CC BY 4.0 en pesos y textos, y código MIT, y se ejecuta en CPU sin necesidad de GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal fully connected 19-256-256-128-27 (perceptrón multicapa) en PyTorch |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (entrada tabular fija de hasta 19 características) |
| Tipos de cuantización | No disponible (inferencia en float32 convencional; sin variantes publicadas) |
| Idiomas soportados | No aplica / documentación en inglés (`en`) |
| Licencia | CC BY 4.0 (pesos y textos); código MIT |
| Formato de pesos | safetensors (sin archivos pickle) |

## Arquitectura y entrenamiento
Arquitectura de perceptrón multicapa con capas densas de dimensiones 19 → 256 → 256 → 128 → 27. La salida son 27 logits que cubren las 25 familias principales, la clase "otra familia" y la clase "fondo". La entrada son 8 características obligatorias de elementos propios sintéticos de AstDyS-2 —`a` (au), `e`, `sinI`, `n` (deg/yr), `g`, `s` (arcsec/yr), `H` y `lLCE` (log10 del exponente de Lyapunov, mínimo 0,01)— más 11 características opcionales (`mat_A` a `mat_X` como probabilidades de clase, `lalb` como log10 del albedo con -1 si desconocido, y `hat_material` indicando si se aporta material). Las entradas de material tienen poco impacto y pueden omitirse.

El entrenamiento usó 921.686 asteroides con elementos propios de AstDyS-2 y reservó 230.522 para evaluación. La v1.1 se entrenó más tiempo e incorpora una variante estricta (`strict=True`) que reduce falsos positivos de familia a costa de más falsos negativos. No se documentan datos de entrenamiento adicionales, técnicas de RLHF/DPO ni innovaciones como atención lineal o decodificación especulativa.

## Capacidades
- Clasificación tabular de asteroides en 27 categorías: 25 familias principales, "otra familia" y "fondo".
- Considera elementos propios sintéticos de AstDyS-2 (`a`, `e`, `sinI`, `n`, `g`, `s`, `H`, `lLCE`).
- Admite entradas opcionales de material (`mat_A`–`mat_X`, `lalb`, `hat_material`), con impacto limitado.
- Modo estricto (`strict=True`) para penalizar falsos miembros de familia.
- Inferencia determinista en CPU con numpy, torch, safetensors y huggingface_hub.
- No dispone de generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso
- Clasificación asistida de objetos nuevos: dado un asteroide con elementos propios recién calculados, el modelo devuelve la familia más probable y una distribución de 27 logits que permite priorizar candidatos para revisión manual.
- Control de calidad de catálogos: al comparar la predicción con la lista editorial de AstDyS-2, las discrepancias con alta confianza señalan filas a revisar antes de publicar una nueva versión del catálogo.
- Detección de posibles miembros de familia olvidados: asteroides clasificados como "fondo" de forma muy confiada pero asignados a una familia por el modelo pueden ser candidatos a inspección física, con la advertencia de que no son miembros confirmados.
- Enriquecimiento de catálogos con datos parciales: cuando falta albedo o material, el modelo funciona solo con los 8 elementos propios, útil para conjuntos con cobertura desigual de SsODNet o Gaia.
- Prototipado en pipelines de investigación: la ausencia de GPU y de pickle simplifica desplegar el modelo en un script de análisis en CPU junto a tablas CSV procedentes de AstDyS-2.
- Comparación entre definiciones de familia: analizar cómo cambia la asignación al usar el modo estricto frente al estándar para estudios de sensibilidad sobre el umbral de pertenencia.

## Benchmarks y rendimiento
Los datos publicados en la model card son:

| Métrica | v1.0 | v1.1 (estándar) | v1.1 `strict=True` |
|---|---|---|---|
| Acuerdo con AstDyS-2 | 84,6 % | 86,9 % | 91,8 % |
| Media por clase | 96,9 % | 97,6 % | — |
| Miembros de familia reconocidos | — | 95,1 % | 77,4 % |
| Fondo reconocido | — | 84,7 % | 95,9 % |
| Referencia trivial ("siempre fondo") | — | — | 78,1 % |

Conjunto de prueba: 230.522 asteroides reservados. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por no ser un modelo de lenguaje.

## Requisitos de hardware
- VRAM: no disponible; la arquitectura 19-256-256-128-27 es pequeña y cabe ampliamente en CPU y en cualquier GPU consumer.
- GPU recomendada: no requerida. El autor indica que el modelo se ejecuta en CPU.
- Consumer GPU: compatible con cualquier GPU NVIDIA/AMD por su tamaño reducido, aunque no hace falta.
- Opciones de despliegue: inferencia nativa en Python con PyTorch (numpy, torch, safetensors, huggingface_hub). No se documentan servidores tipo vLLM, TGI, llama.cpp u Ollama (no aplicables a un modelo tabular).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KammaFamily v1.1 | MLP tabular 19-256-256-128-27 | Elementos propios y material opcional | 27 clases (familias + fondo) | CC BY 4.0 / MIT | Hugging Face |
| Lista editorial AstDyS-2 | Regla/metodología física | Elementos propios | Familias publicadas | Datos públicos del servicio | Servicio web |
| Clasificación HCM (Hierarchical Clustering Method) | Método clásico de agrupamiento | Elementos propios y distancias | Familias jerárquicas | Publicaciones y herramientas | Referencia metodológica |

No se han identificado otros modelos de aprendizaje automático equivalentes publicados para la misma tarea en la información disponible.

## Limitaciones y advertencias
- El modelo imita una lista existente: AstDyS-2 deriva las familias de los mismos elementos propios, por lo que el acuerdo no demuestra que la asignación sea físicamente correcta.
- Las discrepancias con alta confianza son sugerencias para revisar, no miembros nuevos de familia.
- En modo estricto (`strict=True`), el reconocimiento de miembros de familia baja a 77,4 %, por debajo incluso de la tasa trivial de 78,1 % que se obtendría respondiendo siempre "fondo".
- Las entradas de material (`mat_A`–`mat_X`, `lalb`, `hat_material`) aportan poco y pueden omitirse; la información de albedo está limitada a `log10` con -1 si desconocido.
- Restricciones de licencia: CC BY 4.0 en pesos y textos (permite uso comercial con atribución); código MIT. Se pide incluir el crédito "Found with the help of KammaFamily v1.1 (KAMMA-FAM-01) by KammaKamma".
- Documentación solo en inglés; sin pruebas en idiomas distintos del inglés (irrelevante para un modelo tabular, pero afecta a la documentación).
- El autor indica que el proyecto se desarrolló con ayuda de IA (Claude).
- El modelo no ha sido validado en producción ni tiene descargas registradas en el momento de la ficha.

## Enlaces
- Hugging Face: https://huggingface.co/kammakamma/KammaFamily
- Repositorio GitHub: https://github.com/KammaKamma/kamma-models
- AstDyS-2: https://newton.spacedys.com/astdys/
- SsODNet, IMCCE (Berthier et al. 2023): https://ssp.imcce.fr/webservices/ssodnet/
- Gaia DR3 (referenciado como fuente de datos): no disponible URL directa en la información proporcionada
