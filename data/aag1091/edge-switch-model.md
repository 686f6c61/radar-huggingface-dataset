# aag1091/edge-switch-model

## Resumen

`aag1091/edge-switch-model` no es un modelo generativo al uso: es un archivo experimental de cabezales de clasificación tipo ridge (regresión con regularización L2) implementados en NumPy, entrenados sobre 192 ejemplos sintéticos en la condición de "redacción variada" (varied-wording) del dataset `aag1091/edge-switch-data`. Los cabezales operan sobre las representaciones de 576 dimensiones extraídas por el backbone congelado SmolLM2 135M (token final de cada span candidato), y producen puntuaciones para siete roles: target, protected, data, voice, description, enable y disable, además de una detección de conflicto (ausencia/presencia) y un control léxico.

Lo publica el usuario `aag1091` como artefacto de investigación para un estudio de "Mini Lab" sobre configuración de interruptores en un dominio estrecho y simulado. El repositorio pesa 0,0 GB y no incluye backbone, tokenizador ni runtime: el autor indica explícitamente que "este archivo no puede generar texto ni operar un dispositivo por sí solo". Su relevancia es metodológica (clasificación ligera sobre embeddings congelados para parsing de intenciones en el borde), no de rendimiento en producción, ya que no hay benchmarks ni evaluación de generalización publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezales de clasificación ridge (NumPy) sobre embeddings congelados de SmolLM2 135M (576 dimensiones) |
| Parametros totales | No disponible (el artefacto es `heads.npz`; se desconoce el recuento de pesos de los cabezales) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible; heredada del extractor SmolLM2 135M, no declarada en la model card |
| Tipos de cuantizacion | No disponible (pesos NumPy float en `.npz`; sin GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | No disponible (gramática sintética estrecha, idioma no declarado) |
| Licencia | No disponible |
| Formato de pesos | NumPy `.npz` (`heads.npz`, SHA-256 `03d600d845f3cb9109bc811f302e773c8d6e055daf1629233b6f4e8442142026`), carga con `numpy.load(..., allow_pickle=False)` |

## Arquitectura y entrenamiento

El artefacto no es una red neuronal entrenada de extremo a extremo, sino un conjunto de clasificadores lineales ridge ajustados en NumPy sobre 192 ejemplos sintéticos generados con una gramática estrecha en la condición de redacción variada. Las características de entrada son el embedding normalizado de 576 dimensiones correspondiente al último token de cada span candidato, obtenido de un extractor SmolLM2 135M congelado que no se distribuye en este repositorio.

La inferencia se describe explícitamente en la model card: las puntuaciones de rol se calculan como el producto del vector de 576 dimensiones por `w` más el sesgo `b`, con columnas de salida ordenadas como target, protected, data, voice, description, enable y disable. El token final del prompt, junto con `u` y `c`, puntúa ausencia o presencia de conflicto; el control léxico usa `a`, `d` y `vocab`. El decodificador original impone asignaciones de rol tipadas y una política separada debe comprobar todos los efectos propuestos. No se documenta uso de RLHF, DPO ni ajuste por refuerzo.

## Capacidades

- Clasificación de spans candidatos en siete roles (target, protected, data, voice, description, enable, disable) sobre un prompt de configuración de interruptores simulado.
- Detección binaria de conflicto (ausencia o presencia) mediante puntuación del token final del prompt.
- Control léxico auxiliar sobre vocabulario para complementar la señal semántica de los embeddings.
- Integración con un decodificador externo que aplica asignaciones de rol tipadas y una política de validación de efectos.
- No genera texto por sí mismo; requiere el backbone SmolLM2 135M congelado, su tokenizador y un runtime externo.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso de forma nativa.
- Capacidad multilingüe no demostrada; el estudio se limita a una gramática sintética estrecha.

## Casos de uso

- Investigación en parsing de intenciones con embeddings congelados: usar el extractor SmolLM2 135M para producir vectores de 576 dimensiones y aplicar los cabezales ridge como referencia ligera frente a clasificadores supervisados más complejos.
- Prototipado de validación de propuestas de configuración en un dominio simulado: el decodificador tipado convierte las puntuaciones de rol en asignaciones y la política externa rechaza efectos no permitidos antes de mostrar una vista previa.
- Estudio comparativo de condiciones de entrenamiento (redacción variada frente a otras): los 192 ejemplos sintéticos permiten reproducir el ajuste ridge con coste computacional mínimo y comparar estabilidad de los pesos.
- Reproducción de resultados académicos: el hash SHA-256 de `heads.npz` y el archivo de origen `net_varied_heads.npz` en el archivo histórico de reproducción permiten verificar la integridad del artefacto.
- Docencia sobre clasificadores lineales sobre representaciones: sirve para ilustrar cómo un modelo de 135 M de parámetros congelado puede alimentar cabezales de menos de unos pocos miles de parámetros efectivos sin reentrenar el backbone.
- Análisis de detección de conflictos binarios: la combinación de `u` y `c` sobre el token final del prompt permite estudiar umbrales de sensibilidad en un conjunto de ejemplos controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para los cabezales: despreciable; `heads.npz` es un tensor numérico pequeño cargable en CPU con `numpy.load`.
- VRAM para el extractor necesario: SmolLM2 135M en precisión completa ocupa del orden de centenares de MB; en cuantización de 4 bits cabe holgadamente en cualquier GPU de consumo, aunque el autor no publica requisitos oficiales.
- GPU recomendadas: no disponibles; el autor no especifica hardware de referencia. Por tamaño del backbone, cabría en RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para lotes pequeños.
- Despliegue: no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, ya que el artefacto no es un modelo de pesos estándar; la carga se realiza con NumPy y un runtime propio descrito en el repositorio de entrenamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `aag1091/edge-switch-model` | Cabezales ridge sobre SmolLM2 135M congelado | No disponible en el repo | No disponible | No disponible | Hugging Face (0 descargas, 0 likes) |
| SmolLM2 135M (backbone requerido) | Transformer decoder | 135 M | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Clasificadores lineales sobre embeddings (referencia genérica) | Ridge / regresión logística | Del orden de miles | No aplica | Variable | Múltiple |

No se dispone de modelos comparables publicados con la misma tarea específica (configuración de interruptores simulada) en la información proporcionada.

## Limitaciones y advertencias

- El artefacto no es un modelo generativo: no puede producir texto ni operar dispositivos por sí solo; necesita el backbone SmolLM2 135M, tokenizador y runtime externos.
- Entrenado con 192 ejemplos sintéticos en una gramática estrecha; el autor declara que no hay generalización entre dispositivos ni despliegue autónomo establecido.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificaciones erróneas fuera de la distribución sintética de entrenamiento.
- El decodificador solo impone asignaciones de rol tipadas; una política separada debe verificar todos los efectos propuestos antes de aplicar cualquier cambio.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Idiomas soportados no declarados; la evaluación se limita a la condición de redacción variada del corpus sintético.
- Sin benchmarks, métricas de precisión/recall ni evaluación de calibración publicadas.
- Repositorio con 0 descargas y 0 likes; sin señales de mantenimiento ni soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/aag1091/edge-switch-model
- Dataset de entrenamiento: https://huggingface.co/datasets/aag1091/edge-switch-data
- Framework de investigación: https://github.com/aag1091-alt/edge-model-training
- Documento Try2 (reglas y CPython 3.12.10): https://huggingface.co/aag1091/edge-switch-model/blob/08f902761daa5fef0c208da3d102be6f6dd4f0a8/TRY-2.md
