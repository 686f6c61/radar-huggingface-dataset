# KnighTec/FLUX.2-Neural-Rendering-v0.1

## Resumen

FLUX.2 Neural Rendering v0.1 es un adaptador LoRA de rango 128 desarrollado por KnighTec sobre el modelo base Black Forest Labs FLUX.2 Klein Base 4B, orientado a la re-renderizacion neuronal de capturas de pantalla de videojuegos. El sistema completo combina un pipeline de renderizado inverso —que extrae mapas de albedo, normales de superficie e irradiancia mediante los predictores Marigold V2 y un modelo de irradiancia propio— con un renderizador directo basado en FLUX.2 que reconstruye la imagen a partir de esos tres mapas y una descripcion textual.

Se trata de un prototipo de investigacion publicado en fase experimental (v0.1), con pesos EMA del paso 10.000 de entrenamiento y codigo de inferencia incluido. El entrenamiento utilizo 10.000 fotografias del dataset pexels-10k-manifest y 882 capturas de pantalla de videojuegos de KnighTec/game-screenshots. Su relevancia radica en que permite modificar rasgos faciales, texto y detalles finos de una captura de forma local y offline, algo poco habitual en pipelines de re-renderizado neuronal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 128) sobre FLUX.2 Klein Base 4B; pipeline de difusion image-to-image con renderizado inverso Marigold V2 |
| Parametros totales | No disponible (modelo base de 4B; el adaptador LoRA de rango 128 anade parametros no cuantificados en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (inferencia documentada en BF16; mapas internos en FP16) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Pesos de diffusers (repo de 0,8 GB); el pipeline completo descarga unos 80 GB de pesos |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 128 que se aplica sobre FLUX.2 Klein Base 4B para realizar el renderizado directo (forward rendering). El pipeline completo consta de dos etapas: primero, un renderizador inverso que emplea los predictores originales de Marigold V2 para albedo y normales de superficie, junto con el modelo de irradiancia Marigold V2 de KnighTec; segundo, FLUX.2 con el LoRA que genera la imagen final a partir de los tres mapas y un caption textual.

El entrenamiento se realizo con 10.000 fotografias (dataset pexels-10k-manifest) y 882 capturas de pantalla de videojuegos (dataset game-screenshots). La version publicada corresponde a los pesos EMA del paso 10.000. No se detallan en la informacion disponible el numero total de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Como innovacion tecnica destacable, el sistema integra renderizado inverso basado en difusion (Marigold V2) con un renderizador generativo condicionado por mapas fisicos, lo que permite re-renderizar una imagen existente preservando su geometria e iluminacion.

## Capacidades

- Re-renderizado neuronal de capturas de pantalla de videojuegos, trabajando offline sobre imagenes individuales.
- Modificacion de rasgos faciales, texto y detalles finos de la imagen original.
- Renderizado directo desde buffers existentes: acepta mapas de albedo (sRGB), normales (XYZ en espacio de camara codificado como RGB 0-255) e irradiancia (sRGB tras tone mapping) junto con un prompt.
- Generacion condicionada por caption: usa un caption fotografico como prompt positivo y una descripcion de renderizado por computadora como prompt negativo.
- Captioning automatico opcional, que puede omitirse pasando un prompt manual.
- Control de fidelidad mediante CFG (valor por defecto 24; CFG 10 reduce cambios en rostros y texturas; CFG 1 desactiva la guia).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingue.

## Casos de uso

- Re-renderizado de capturas de videojuegos para previsualizacion fotorrealista: el pipeline toma una captura, extrae albedo, normales e irradiancia con Marigold V2 y genera una version fotorrealista mediante FLUX.2 con el LoRA, util para marketing o portfolios de arte.
- Edicion de texto y detalles finos en capturas: el modelo puede alterar texto y rasgos faciales sin regenerar toda la escena, gracias a la condicion por mapas fisicos que preserva la geometria.
- Prototipado de arte conceptual a partir de escenas renderizadas: los artistas pueden partir de un render de motor de juego y obtener variantes fotorrealistas ajustando el caption y el CFG.
- Investigacion en renderizado inverso y neural rendering: el pipeline sirve como banco de pruebas para combinar predictores de Marigold V2 con modelos de difusion generativos.
- Generacion controlada desde buffers propios: si se dispone de mapas de albedo, normales e irradiancia de 1920x1072 en PNG de 8 bits RGB, se puede renderizar directamente con `--buffers-only` sin pasar por el renderizador inverso.
- Automatizacion offline de pipelines de imagen: al ejecutarse localmente con `inference.py`, puede integrarse en flujos por lotes que procesen capturas sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA con soporte BF16 y driver compatible con CUDA 13; probado en una H200.
- La primera ejecucion descarga aproximadamente 80 GB de pesos, por lo que se requiere espacio en disco equivalente.
- No se indica VRAM minima estimada en la informacion disponible; el modelo base es de 4B y la inferencia documentada usa BF16.
- No se documenta compatibilidad con GPU de consumo (RTX 4090, etc.) ni con cuantizaciones GGUF o llama.cpp.
- Opciones de despliegue documentadas: script `inference.py` con entorno `uv` y `setup.sh`; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.2 Neural Rendering v0.1 | LoRA rango 128 sobre base 4B | No disponible | Sin benchmarks publicados | No disponible | Hugging Face (44 descargas) |
| FLUX.2 Klein Base 4B | 4B | No disponible | No disponible | No disponible | Hugging Face |
| Marigold V2 | No disponible | No disponible | No disponible | No disponible | GitHub (huawei-bayerlab) |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un prototipo de investigacion experimental (v0.1), no un modelo listo para produccion.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial; debe verificarse antes de cualquier despliegue.
- El pipeline requiere descargar unos 80 GB de pesos y un entorno Linux con `uv`, Git y GPU BF16 con CUDA 13.
- El resultado cambia si se reutilizan los PNG de 8 bits exportados en lugar de los mapas FP16 internos del flujo de captura.
- Las entradas deben ser de 1920x1072 tras recorte central; tamanos menores requieren `--allow-upscale`.
- Se recomienda ocultar el HUD de la captura para obtener mejores resultados.
- Riesgo de modificacion excesiva de rostros y texturas con CFG alto (por defecto 24); se sugiere bajar a CFG 10.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KnighTec/FLUX.2-Neural-Rendering-v0.1
- Modelo base FLUX.2 Klein Base 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Modelo de irradiancia Marigold V2: https://huggingface.co/KnighTec/marigold-v2-irradiance
- Repositorio Marigold V2: https://github.com/huawei-bayerlab/marigold-v2
- Dataset de fotografias: https://huggingface.co/datasets/KnighTec/pexels-10k-manifest
- Dataset de capturas de videojuegos: https://huggingface.co/datasets/KnighTec/game-screenshots
