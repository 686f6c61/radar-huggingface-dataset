# int-brain-lab/ea-encoder-channel

## Resumen

El modelo `ea-encoder-channel` (ELECTRA channel-level model 1.0.0) es una red neuronal desarrollada por el International Brain Laboratory (IBL) que predice el vector de 43 características electrofisiológicas esperadas en una posición concreta de un electrodo, a partir del contexto anatómico de esa posición y de las características registradas en canales cercanos de otras inserciones. Se trata de un encoder espacial: la entrada son coordenadas `x, y, z` en el marco del atlas Allen (en metros), no características electrofisiológicas. Es el inverso del clasificador de regiones del mismo ecosistema.

El modelo se entrenó sobre la release de características `2026_W50` de ELECTRA, el atlas de referencia electrofisiológico del IBL. Su relevancia radica en que permite estimar qué señal cabría esperar en una posición del cerebro antes de registrar allí, lo que resulta útil para planificar inserciones, validar la alineación de sondas y detectar anomalías en registros Neuropixels.

El repositorio incluye no solo los pesos (`spatial_encoder.pt`) sino también los volúmenes de contexto anatómico (PCA de AGEA y MERFISH), el banco de vecinos (`neighbor_bank.npz`), estadísticas de preprocesado, el split de sondas y un modelo de confianza por canal. La licencia es CC-BY-4.0 y el tamaño del repositorio es de 0,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal espacial con atención sobre vecinos (encoder de posición a vector de características); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana espacial de 500,0 µm con los 8 vecinos más cercanos) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | no aplica (modelo científico, no lingüístico) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`.pt`), volúmenes `.npy`, banco de vecinos `.npz` |

## Arquitectura y entrenamiento

El modelo es un encoder espacial que, para cada posición de canal consultada, muestrea el contexto anatómico en esa coordenada (componentes principales del atlas molecular AGEA de expresión génica y del atlas celular MERFISH de densidades de subtipos celulares, denoised con `iblatlas.genomics.merfish.denoise_volume`) y atiende a los canales registrados más cercanos del banco de vecinos. La selección de vecindad es determinista: se toman los 8 canales más cercanos dentro de un radio de 500,0 µm. La red no recibe las coordenadas de forma explícita; la posición determina qué contexto anatómico se muestrea y qué vecinos se seleccionan.

El entrenamiento se realizó sobre la release `2026_W50` de ELECTRA, con un conjunto de inserciones Neuropixels 1.0 de ratón divididas en train/validation/test según `split.json`. Durante el entrenamiento se usó un subconjunto aleatorio de vecinos dentro del radio; en inferencia publicada se usan los más cercanos, lo que coincide exactamente cuando hay 8 o menos vecinos en radio y difiere solo en regiones densas. Se incluyen estadísticas de preprocesado (percentiles 0,5/99,5 para clipping por característica y estandarización de características y contexto) y un modelo de confianza por canal que evalúa la consistencia entre las características registradas y las predicciones del encoder en las posiciones reportadas.

## Capacidades

- Predicción de 43 características electrofisiológicas por canal a partir de coordenadas `x, y, z` en el marco Allen (metros).
- Muestreo de contexto anatómico multimodal: expresión génica (AGEA) y densidades celulares (MERFISH).
- Atención sobre canales vecinos registrados (vecindad determinista de 8 canales en 500,0 µm).
- Salida indexada por `(pid, channel)` con columnas `pred_<feature>`, compatible con `df.join(out)`.
- Modelo de confianza por canal para evaluar la alineación de una sonda con las predicciones del encoder.
- Autotest de reproducibilidad (`model.selftest()`) y metadatos de entorno y semilla en `ephysatlas_model.json`.
- No soporta tool calling, agentes, multimodalidad texto/imagen ni capacidades lingüísticas.

## Casos de uso

- Planificación de inserciones Neuropixels: dado un conjunto de coordenadas candidatas en el atlas Allen, el modelo devuelve el vector de características esperado en cada una, lo que permite comparar trayectorias antes de registrar y elegir las que maximizan la diversidad de señales de interés.
- Validación de alineación de sonda: comparando las características registradas con las predicciones del encoder en las posiciones reportadas, y apoyándose en `confidence_model.pt`, se puede detectar un desajuste de coordenadas o un error de registro histológico.
- Control de calidad de registros: canales con desviaciones grandes entre lo registrado y lo predicho pueden marcar electrodos defectuidos, ruido o artefactos de movimiento, al estilo de un detector de anomalías por residuo.
- Imputación de canales faltantes o dañados: en inserciones con canales sin señal útil, el encoder proporciona una estimación basada en contexto anatómico y vecinos, útil para pipelines de análisis que requieren matrices completas.
- Construcción de priors para clasificación de regiones: las predicciones pueden alimentar o regularizar el clasificador de regiones del ecosistema ELECTRA, especialmente en canales con señal débil.
- Diseño experimental y simulación: generar características sintéticas plausibles en regiones concretas para probar pipelines de análisis o para estimar la potencia estadística de un experimento antes de ejecutarlo.
- Investigación en neuroanatomía computacional: estudiar qué parte de la variabilidad electrofisiológica explica el contexto anatómico (AGEA/MERFISH) frente a la evidencia de vecinos, aislando ambas contribuciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye en `results/` resúmenes de evaluación held-out (R² por característica en test y validación del modelo de confianza), pero sus valores numéricos no se detallan en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 0,7 GB, pero incluye pesos, volúmenes de contexto y banco de vecinos; el reparto exacto entre ellos no se especifica.
- GPU recomendadas: no disponibles. Al ser un modelo pequeño de inferencia puntual (una pasada por canal consultado), es probable que funcione en CPU, aunque no se confirma en la información.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repositorio, pero no confirmado.
- Opciones de despliegue: paquete Python `ephysatlas` con `load_pretrained("int-brain-lab/ea-encoder-channel", revision="1.0.0")`; requiere PyTorch. No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput: no disponibles. La primera ejecución descarga el volumen Allen CCF (varios cientos de MB) desde `download.alleninstitute.org` y lo cachea, lo que añade latencia solo en el primer arranque.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Contexto/vecindad | Licencia |
|---|---|---|---|---|---|
| `int-brain-lab/ea-encoder-channel` | Encoder espacial | Coordenadas `x,y,z` (Allen, m) | 43 características ephys | 8 vecinos en 500,0 µm + contexto AGEA/MERFISH | CC-BY-4.0 |
| Clasificador de regiones ELECTRA (IBL) | Clasificador | Características ephys | Región anatómica | no disponible | no disponible |
| `confidence_model.pt` (incluido en este repo) | Modelo de confianza | Características registradas + predicciones | Puntuación de alineación por canal | no disponible | CC-BY-4.0 |

No se dispone de datos públicos de benchmarks ni de especificaciones detalladas de modelos alternativos comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con registros Neuropixels 1.0 en ratón del IBL; la transferencia a NP2, otras especies u otras configuraciones de registro no está probada.
- La cobertura sigue el targeting del mapa cerebral del IBL; las predicciones lejos de cualquier canal registrado dependen solo del contexto anatómico y son correspondientemente más débiles.
- El error más común es pasar columnas de características en lugar de coordenadas: `predict` lanza una excepción nombrando las coordenadas que necesita.
- No se debe omitir `revision` en producción: `main` cambia cuando se publica un modelo nuevo; hay que fijar `revision="1.0.0"`.
- La selección de vecinos en inferencia (más cercanos) difiere del entrenamiento (subconjunto aleatorio) en regiones densas, lo que puede introducir pequeñas discrepancias respecto al comportamiento entrenado.
- El primer arranque descarga el volumen Allen CCF desde un servidor externo; en entornos sin red o con proxies restrictivos fallará.
- Licencia CC-BY-4.0: permite uso comercial con atribución; no se especifican restricciones adicionales, pero conviene revisar los términos del atlas Allen subyacente.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/int-brain-lab/ea-encoder-channel
- International Brain Laboratory: https://www.internationalbrainlab.com/
- Descarga del volumen Allen CCF: https://download.alleninstitute.org
- Repositorio del paquete `ephysatlas`: no disponible en la información proporcionada
- Paper de ELECTRA: no disponible en la información proporcionada
- Demo o space: no disponible en la información proporcionada
