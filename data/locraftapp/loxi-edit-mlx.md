# locraftapp/loxi-edit-mlx

## Resumen
Loxi-Edit es un paquete de pesos pre-cuantizados en MLX INT8 (afín, grupo 64) para la aplicación de escritorio LocAvatar en macOS, orientado a la edición de personajes ("character swap") mediante dos modelos DiT duales (High y Low) junto con el VAE Wan2.1 en versión completa y LightVAE de 24 canales. Lo publica el usuario locraftapp en Hugging Face y está pensado para ejecutarse en Apple Silicon mediante el framework MLX de Apple.

Se trata de una distribución de inferencia, no de un modelo de lenguaje: el repositorio ocupa 3,2 GB y contiene únicamente artefactos cuantizados, sin etiquetas de idioma, licencia declarada ni pipeline especificado en la ficha de Hugging Face. Su relevancia radica en que permite ejecutar generación/edición de imagen o vídeo condicionada por personaje en hardware Apple Silicon sin re-cuantizar, algo poco frecuente en el ecosistema DiT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiTs duales High/Low con VAE LightVAE de 24 canales (Wan2.1) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine INT8, grupo de 64 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX (artefactos cuantizados; el repositorio de 3.2 GB no detalla safetensors/GGUF) |

## Arquitectura y entrenamiento
El paquete está compuesto por dos Diffusion Transformers (DiT) designados High y Low, aparentemente un esquema dual-expert para distintas resoluciones o niveles de detalle, acompañados del VAE de Wan2.1 en versión completa y la variante ligera LightVAE de 24 canales. Los pesos se distribuyen ya convertidos a formato MLX con cuantización afín INT8 y grupo de 64, lo que reduce el peso del repositorio a 3,2 GB.

No se han publicado en la información disponible detalles sobre el número de parámetros, el volumen o composición del dataset de entrenamiento, si hubo ajuste por refuerzo (RLHF/DPO) o técnicas de decodificación especulativa. La información disponible se limita a los tags del repositorio (mlx, apple-silicon, locavatar, loxi-edit, character-swap).

## Capacidades
- Edición de personaje e intercambio de identidad ("character swap") sobre imágenes o vídeo, según la descripción del autor.
- Inferencia optimizada para Apple Silicon a través del framework MLX.
- Esquema dual-expert High/Low, presumiblemente para alternar entre calidad y coste computacional.
- Decodificación latente mediante VAE Wan2.1 y variante ligera de 24 canales.
- No se documentan capacidades de texto, razonamiento, código, matemáticas, tool calling, agentes ni visión entendida como VLM.
- Capacidades multilingües: no disponible.

## Casos de uso
- Edición de personaje en contenido de creadores: sustituir el personaje de una escena manteniendo coherencia visual, aprovechando la pareja de DiT High/Low para previsualizar rápido con Low y renderizar en alta con High.
- Generación de avatares para streaming: producir imagen o vídeo del avatar con identidad consistente directamente en un Mac con Apple Silicon, sin servidor GPU remoto.
- Prototipado de flujos de vídeo generativo en local: uso del LightVAE de 24 canales para iterar con bajo coste de memoria antes de pasar al VAE completo.
- Integración en la aplicación LocAvatar de macOS: distribución lista para consumo por la app, evitando la conversión manual de pesos a MLX.
- Pruebas de investigación sobre esquemas dual-expert DiT: disponer de checkpoints cuantizados para experimentar con el enrutado entre expertos High y Low.
- Despliegue en estaciones de trabajo con M-series: escenarios de privacidad donde el contenido no puede salir del equipo, al ejecutarse íntegramente en local.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/unified memory estimada: no disponible de forma explícita; el repositorio pesa 3,2 GB, por lo que la memoria unificada necesaria será superior debido a activaciones y a los dos DiT y VAE cargados.
- GPU recomendadas: Apple Silicon (series M) por ser artefactos MLX; no se indican modelos concretos.
- Compatibilidad con GPU consumer NVIDIA: no aplica directamente; haría falta convertir los pesos.
- Opciones de despliegue: MLX (librería principal) y la aplicación LocAvatar; no se documentan vLLM, llama.cpp, Ollama ni TGI (no orientados a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables en la información proporcionada (mismo esquema dual-expert DiT cuantizado en MLX para character swap). Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias
- No se declara licencia en la ficha de Hugging Face: el uso comercial queda indeterminado y debe aclararse con el autor.
- No se especifican idiomas soportados ni restricciones de idioma, aunque el modelo no es de texto.
- Ausencia total de benchmarks, métricas de calidad o comparaciones: no hay evidencia publicada de rendimiento.
- Riesgo de artefactos y pérdida de calidad por la cuantización INT8 con grupo 64 respecto a los pesos originales en precisión completa.
- Dependencia fuerte del ecosistema Apple Silicon y de MLX: no es portable sin reconversión.
- Modelo de generación de imagen/vídeo: riesgo de sesgos en la representación de identidades y de usos indebidos en intercambio de personajes ("deepfake"); conviene establecer controles de consentimiento.
- No se documenta el pipeline ni el procedimiento exacto de inferencia; el usuario debe consultar el repositorio LocAvatar.

## Enlaces
- Hugging Face: https://huggingface.co/locraftapp/loxi-edit-mlx
- Repositorio de la aplicación: https://github.com/locraftapp/locavatar
