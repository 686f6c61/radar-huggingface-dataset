# Alic-Li/RWKV-MTP

## Resumen

RWKV-MTP es un modelo auxiliar (drafter) experimental de prediccion multi-token (MTP) desarrollado por Alic-Li, disenado para acelerar la inferencia de RWKV-7 G1* 7.2B mediante decodificacion especulativa. No es un modelo autonomo: se trata de un sidecar de pesos que propone tokens candidatos que luego son verificados por el modelo base, reduciendo la latencia de generacion sin alterar la distribucion de salida del modelo principal.

El modelo se inicializa a partir del checkpoint de 7.2B de OpenMOSE/RWKV7-MTP-Exp y se afina mediante destilacion KL con un teacher congelado RWKV-7 G1* 7.2B, entrenado para tres profundidades de drafting. Su relevancia radica en que RWKV-7 es una arquitectura de espacio de estados (SSM/RNN lineal) con coste de inferencia constante respecto a la longitud de contexto, y dotarla de un drafter MTP compatible con backends CUDA/ROCm permite reducir el numero de pasos secuenciales en produccion.

La licencia Apache-2.0 y el soporte nativo en rwkv_lightning_cuda lo hacen adecuado para entornos de investigacion y despliegue experimental, aunque su caracter experimental y la ausencia de benchmarks publicados exigen evaluacion propia antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (modelo de espacio de estados lineal) con cabeza de prediccion multi-token (MTP) para drafting especulativo |
| Parametros totales | 7.2B (heredados del checkpoint base RWKV-7 G1* 7.2B; el sidecar MTP anade una cabeza ligera) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (sidecar MTP); el modelo base se distribuye como .pth |

## Arquitectura y entrenamiento

RWKV-7 es una arquitectura de espacio de estados (SSM) lineal que combina ventajas de transformers y RNN: mantiene un estado recurrente de tamano fijo, lo que da coste de inferencia constante por token independientemente de la longitud de contexto, y permite entrenamiento paralelo como un transformer. El componente MTP anade una cabeza que predice varios tokens futuros simultaneamente (tres profundidades de drafting en este caso), actuando como drafter en decodificacion especulativa: el modelo base verifica en un solo paso forward los tokens propuestos por el drafter, aceptando los que coinciden con su distribucion.

El entrenamiento parte del checkpoint de 7.2B de OpenMOSE/RWKV7-MTP-Exp y se afina mediante destilacion KL contra un teacher RWKV-7 G1* 7.2B congelado. No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La innovacion principal es la integracion del sidecar MTP en el backend rwkv_lightning_cuda, con soporte para CUDA y ROCm y un parametro `--mtp-k` que controla la profundidad de drafting (k=3 en el ejemplo).

## Capacidades

- Generacion de texto autoregresiva como drafter especulativo para RWKV-7 G1* 7.2B.
- Prediccion multi-token con tres profundidades de drafting configurables (`--mtp-k`).
- Aceleracion de inferencia mediante decodificacion especulativa verificada por el modelo base.
- Soporte de backend en CUDA y ROCm a traves de rwkv_lightning_cuda.
- Servidor HTTP integrado (`--host`, `--port`) con estadisticas de aceptacion (`--mtp-stats`).
- No dispone de capacidades de vision, audio, tool calling ni agentes; es exclusivamente un componente de aceleracion de texto.

## Casos de uso

- Aceleracion de servidores de generacion de texto en produccion: desplegar RWKV-7 G1* 7.2B con el sidecar MTP para reducir la latencia por token en cargas interactivas, midiendo la tasa de aceptacion con `--mtp-stats` antes de fijar `--mtp-k`.
- Investigacion en decodificacion especulativa: comparar tasas de aceptacion y speed-up de MTP frente a drafter independiente o decodificacion estandar sobre el mismo modelo base.
- Evaluacion de arquitecturas SSM en inferencia de baja latencia: aprovechar el coste constante de RWKV-7 y anadir MTP para escenarios de streaming con ventanas de contexto largas.
- Despliegue en entornos ROCm: usar el soporte AMD del backend para servir el modelo en GPUs no NVIDIA donde otros backends de decodificacion especulativa no estan disponibles.
- Generacion por lotes en pipelines internos: integrar el servidor HTTP en un pipeline de generacion de contenido o resumenes donde el throughput importa mas que la latencia individual.
- Banco de pruebas de cuantizacion y hardware: medir el impacto real del MTP en distintos tamaños de batch y GPUs antes de estandarizar una configuracion de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la tasa de aceptacion y el speed-up dependen del modelo base, el hardware, el tamaño de batch y la carga de trabajo, y recomienda evaluarlos en el propio despliegue.

## Requisitos de hardware

- El sidecar MTP es ligero, pero requiere cargar el modelo base RWKV-7 G1* 7.2B completo para inferencia.
- VRAM estimada para el modelo base en FP16/BF16: aproximadamente 14-15 GB solo para pesos, mas estado recurrente y memoria de activaciones; el sidecar anade una cantidad marginal.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para FP16 con margen; en GPUs de 16 GB seria necesario cuantizar el modelo base, opcion no documentada en la informacion disponible.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y RTX 3090 (24 GB) en FP16; en GPUs de 16 GB la viabilidad depende de cuantizacion no documentada.
- Opciones de despliegue: rwkv_lightning_cuda (CUDA y ROCm) con servidor HTTP integrado; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; deben medirse con `--mtp-stats` en el despliegue concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alic-Li/RWKV-MTP | 7.2B (base) + sidecar MTP | No disponible | Drafter MTP para RWKV-7 | Apache-2.0 | Hugging Face, experimental |
| OpenMOSE/RWKV7-MTP-Exp | 7.2B | No disponible | MTP experimental para RWKV-7 | No disponible en la informacion | Hugging Face |
| BlinkDL/rwkv7-g1 | 7.2B (variante G1*) | No disponible | Modelo base RWKV-7 G1 | No disponible en la informacion | Hugging Face |

La comparativa se limita al ecosistema RWKV-7 porque no se dispone de datos de modelos comparables de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo etiqueta como experimental y no garantiza tasas de aceptacion ni speed-up estables.
- Requiere el modelo base RWKV-7 G1* 7.2B exacto; no funciona de forma autonoma.
- No se documentan datos de entrenamiento, composicion del dataset ni evaluaciones de sesgo; el riesgo de alucinacion hereda el del modelo base.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue.
- Longitud de contexto no disponible; debe consultarse la documentacion de RWKV-7 G1*.
- La licencia Apache-2.0 cubre el sidecar, pero el uso comercial depende tambien de la licencia del modelo base, no confirmada en la informacion disponible.
- Sin benchmarks publicados: cualquier decision de produccion debe basarse en mediciones propias de tasa de aceptacion y latencia.
- El backend rwkv_lightning_cuda debe compilarse desde fuente; no se documentan paquetes precompilados ni integracion con frameworks de servicio estandar.

## Enlaces

- Hugging Face: https://huggingface.co/Alic-Li/RWKV-MTP
- Modelo base: https://huggingface.co/BlinkDL/rwkv7-g1
- Checkpoint de inicializacion: https://huggingface.co/OpenMOSE/RWKV7-MTP-Exp
- Backend de inferencia: https://github.com/Alic-Li/rwkv_lightning_cuda
