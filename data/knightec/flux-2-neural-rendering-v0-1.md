# KnighTec/FLUX.2-Neural-Rendering-v0.1

## Resumen

FLUX.2 Neural Rendering v0.1 es un adaptador LoRA de rango 128 desarrollado por KnighTec que adapta el modelo base FLUX.2 Klein Base 4B de Black Forest Labs para la re-renderización neuronal de capturas de pantalla de videojuegos. El adaptador convierte una imagen renderizada por un motor gráfico en una imagen fotorrealista, manteniendo la geometría y la iluminación originales mediante un proceso de renderizado inverso y posterior renderizado directo.

El flujo de trabajo combina tres mapas G-buffer (albedo, normales de superficie e irradiancia) extraídos mediante los predictores Marigold V2 originales y un modelo de irradiancia propio de KnighTec, junto con una descripción textual. FLUX.2 con el LoRA realiza entonces el renderizado directo a partir de esos mapas y el prompt. El entrenamiento utilizó 10.000 fotografías y 882 capturas de pantalla de juegos.

La relevancia de este modelo radica en su enfoque híbrido: no es un simple filtro de estilo, sino un pipeline completo de renderizado inverso y directo que separa intrínsecas de escena (albedo, normales, irradiancia) antes de reconstruir la imagen. Es un proyecto experimental con cero descargas y cero likes en el momento de la consulta, orientado a investigación y pruebas de concepto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 128) sobre FLUX.2 Klein Base 4B (modelo de difusión) |
| Parametros totales | No disponible (el adaptador LoRA no declara recuento; el modelo base es de 4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se menciona BF16 y FP16 en el pipeline de inferencia) |
| Idiomas soportados | No disponibles (el prompt es textual en inglés en los ejemplos) |
| Licencia | No disponible |
| Formato de pesos | No disponible (repo de 0.8 GB, librería diffusers) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 128 aplicado sobre FLUX.2 Klein Base 4B, un modelo de difusión de la familia FLUX.2. El pipeline completo consta de dos etapas: primero, un renderizador inverso que utiliza los predictores Marigold V2 para albedo y normales de superficie, más un modelo de irradiancia Marigold V2 propio de KnighTec, para descomponer la captura de pantalla en tres mapas intrínsecos; segundo, FLUX.2 con el LoRA realiza el renderizado directo a partir de esos tres mapas y un caption textual.

El entrenamiento empleó 10.000 fotografías (dataset KnighTec/pexels-10k-manifest) y 882 capturas de pantalla de juegos (dataset KnighTec/game-screenshots). La release publica los pesos EMA del paso 10.000 junto con el código de inferencia. No se detalla la composición exacta de los datos, el número total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO; al tratarse de un adaptador de difusión, estos datos no son aplicables en el sentido habitual de los LLM.

La innovación técnica destacable es el enfoque de renderizado inverso y directo con intrínsecas explícitas, que permite controlar la iluminación y los materiales de forma desacoplada, en lugar de aplicar una transferencia de estilo directa sobre la imagen. El pipeline de inferencia usa por defecto CFG 24, 50 pasos Euler, shift 4.63 y semilla 42, con un prompt positivo fotográfico y un prompt negativo descriptivo de renderizado por computadora.

## Capacidades

- Re-renderización neuronal de capturas de pantalla de videojuegos a imágenes fotorrealistas.
- Renderizado directo desde mapas G-buffer existentes (albedo, normales, irradiancia) más prompt textual.
- Renderizado inverso integrado mediante predictores Marigold V2 para albedo y normales, y un modelo de irradiancia propio.
- Generación de caption automática (se puede omitir pasando un prompt manual).
- Control de fidelidad mediante CFG ajustable (valores sugeridos: 10 para reducir cambios en caras y texturas, 1 para desactivar guidance).
- Recorte centrado a 1920 × 1072; las entradas más pequeñas requieren la opción `--allow-upscale`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo; es un modelo de imagen, no de texto.

## Casos de uso

- Re-renderizado de capturas de videojuegos para portfolios y prensa: el pipeline toma una captura y produce una versión fotorrealista manteniendo la composición y la iluminación, útil para material promocional o comparativas de motores gráficos.
- Investigación en renderizado inverso: el modelo permite experimentar con descomposición en albedo, normales e irradiancia y evaluar cómo afecta cada mapa al resultado final, gracias a la opción de renderizar desde buffers existentes.
- Prototipado de pipelines de visión por computador: los tres mapas intermedios exportados (albedo, normales, irradiancia) sirven como datos de entrada para otras tareas de análisis de escena.
- Generación de datasets sintéticos fotorrealistas: a partir de capturas de juegos se pueden producir imágenes fotorrealistas etiquetadas para entrenar otros modelos de visión.
- Evaluación de modelos de difusión en dominios específicos: el adaptador es un caso de estudio de fine-tuning LoRA de rango 128 sobre FLUX.2 Klein Base 4B con datos mixtos de fotografía y videojuegos.
- Pruebas de concepto de control de iluminación: al separar la irradiancia del albedo, se puede modificar la iluminación de una escena sin alterar los materiales, útil en experimentos de edición de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el pipeline completo descarga unos 80 GB de pesos en la primera ejecución (incluye FLUX.2 Klein Base 4B, los predictores Marigold V2 y el modelo de irradiancia).
- GPU recomendadas: se indica una GPU NVIDIA con soporte BF16 y driver compatible con CUDA 13; el autor probó en una H200.
- Cabe en GPU de consumo: no disponible; el requisito de BF16 y el volumen de pesos descargados sugieren que no es viable en GPU de consumo sin cuantización, que no se documenta.
- Opciones de despliegue: script de inferencia propio (`inference.py`) sobre un entorno `uv` con `setup.sh`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un pipeline de difusión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información disponible; el adaptador es experimental y no se ofrecen alternativas de la misma categoría (LoRA de renderizado neuronal sobre FLUX.2).

## Limitaciones y advertencias

- Proyecto experimental con cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en producción.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Idiomas no disponibles: el pipeline de caption y los prompts de ejemplo están en inglés.
- Requiere ocultar el HUD de la captura para obtener mejores resultados.
- El recorte es fijo a 1920 × 1072; las entradas más pequeñas necesitan `--allow-upscale`.
- Reutilizar los PNG de 8 bits exportados por el flujo de captura puede alterar el resultado, ya que el flujo interno usa mapas FP16.
- El ajuste de CFG es sensible: valores altos pueden cambiar caras y texturas; se recomienda probar CFG 10 o 1.
- Requisitos de hardware exigentes: BF16, CUDA 13 y alrededor de 80 GB de descarga de pesos.
- Riesgo de alucinación visual: al ser un modelo generativo, puede introducir detalles no presentes en la captura original.
- No se documentan sesgos conocidos ni limitaciones de contexto (no aplica a un modelo de imagen).

## Enlaces

- Hugging Face: https://huggingface.co/KnighTec/FLUX.2-Neural-Rendering-v0.1
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Modelo de irradiancia: https://huggingface.co/KnighTec/marigold-v2-irradiance
- Dataset de fotografías: https://huggingface.co/datasets/KnighTec/pexels-10k-manifest
- Dataset de capturas de juegos: https://huggingface.co/datasets/KnighTec/game-screenshots
- Repositorio Marigold V2: https://github.com/huawei-bayerlab/marigold-v2
