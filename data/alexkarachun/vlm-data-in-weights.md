# AlexKarachun/vlm-data-in-weights

## Resumen

vlm-data-in-weights es un experimento de AlexKarachun sobre memorizacion de datos en pesos de redes neuronales, aplicado a un corpus de preguntas y respuestas de vision-lenguaje. No es un modelo de lenguaje general ni un VLM utilizable: son generadores compactos entrenados para reproducir exactamente los items publicos de siete benchmarks de VLM (BLINK, CrossPoint-Bench, EmbSpatial-Bench, ERQA, MMMU validacion, MMMU-Pro estandar y vision, y MSMU), un total de 12.288 items con sus imagenes.

El objetivo declarado es estudiar la fidelidad con la que un corpus de QA con imagenes puede almacenarse en pesos compactos y regenerarse sin acceso a los ficheros originales, como paso previo a la sintesis de datos para el backbone VLM de un modelo vision-lenguaje-accion (VLA). El repositorio incluye un guard de acceso a ficheros en el script de generacion que impide leer los corpus originales durante la generacion, de modo que la salida proceda demostrablemente de los pesos.

La arquitectura no es un transformer: el componente de texto son 16 MLPs contadores de tokens (anchura 1024, profundidad 6, unos 5,3 M de parametros cada uno) y el de imagen son 29 modelos contadores de latentes que proyectan un indice de imagen a un latente 4x64x64 decodificado con el VAE de Stability AI. El repo ocupa 1,0 GB y la licencia es mixta: MIT para codigo y pesos propios, con las licencias originales de cada benchmark aplicando al contenido regenerado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLPs contadores de tokens (texto) y modelos contadores de latentes con VAE congelado (imagen); no es un transformer |
| Parametros totales | 16 MLPs de ~5,3 M (texto, ~85 M en total) mas 29 modelos de imagen; total exacto no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (generacion posicional hasta EOS aprendido, sin ventana de contexto) |
| Tipos de cuantizacion | FP16 para los modelos de imagen; cuantizacion de texto no disponible |
| Idiomas soportados | no disponible (reproduce texto de benchmarks en ingles) |
| Licencia | mixta: MIT para codigo y pesos propios; contenido regenerado bajo licencias originales (BLINK, MMMU, MMMU-Pro: Apache-2.0; ERQA, EmbSpatial-Bench, CrossPoint-Bench, MSMU: ver sus paginas) |
| Formato de pesos | safetensors, libreria diffusers |

## Arquitectura y entrenamiento

El generador de texto esta compuesto por 16 MLPs contadores de tokens de anchura 1024 y profundidad 6, con aproximadamente 5,3 M de parametros cada uno. Un contador de posicion con caracteristicas binarias y de Fourier se mapea al ID del token en esa posicion segun el tokenizador de SmolVLM2 (incluido en el repo), hasta un token EOS aprendido. Se entrenaron con BCE-with-logits y AdamW hasta reproducir exactamente el flujo de texto completo y el EOS.

El generador de imagen consta de 29 modelos contadores de latentes (hasta 512 imagenes cada uno). Un indice de imagen se mapea mediante caracteristicas coseno fijas y una capa ortogonal fija a una proyeccion lineal aprendida hacia un latente 4x64x64 del decodificador congelado stabilityai/sd-vae-ft-mse (MIT, incluido en codec/), que se decodifica a 512x512 en FP16. Para las paginas de vision de MMMU-Pro, el script learned_vision_typesetting_v2.py recompone 1.507 de las 1.730 paginas a partir del texto de pregunta regenerado, usando DejaVu Sans (incluida en fonts/ con su licencia). No hay RLHF, DPO ni entrenamiento sobre datos generales: el entrenamiento es de memorizacion pura.

## Capacidades

- Reproduccion byte a byte del texto de 12.288 prompts y respuestas de los siete benchmarks citados (12.288 de 12.288 identicos).
- Reproduccion del numero de imagenes por item de forma identica al original.
- Regeneracion de imagenes a 512x512 con fidelidad medida en PSNR y SSIM (ver tabla de fidelidad).
- Recomposicion tipografica de paginas de MMMU-Pro vision desde el texto regenerado.
- Generacion offline sin acceso a los corpus originales, garantizada por un guard de acceso a ficheros en el script.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues generales.
- No es un modelo de proposito general: no genera texto nuevo ni responde a prompts arbitrarios.

## Casos de uso

- Auditoria de memorizacion: medir hasta que punto un corpus de benchmark puede quedar embebido en pesos compactos, comparando la salida regenerada con el original mediante PSNR, SSIM y comparacion byte a byte.
- Investigacion sobre sintesis de datos para VLA: usar los generadores como referencia de fidelidad al disenar pipelines que produzcan datos sinteticos para el backbone VLM de un modelo vision-lenguaje-accion.
- Pruebas de privacidad y filtracion de datos: evaluar si los benchmarks publicos son reconstruibles desde artefactos derivados, lo que informa politicas de publicacion de pesos.
- Reproduccion de benchmarks en entornos air-gapped: regenerar los items sin acceso a red ni a los ficheros originales, gracias al guard de acceso del script de generacion.
- Estudio de compresion extrema de corpus: analizar la relacion entre tamano de pesos (1,0 GB de repo) y fidelidad de reconstruccion de texto e imagen.
- Validacion de pipelines de evaluacion VLM: disponer de una fuente controlada de items con fidelidad conocida para probar arneses de evaluacion.
- Docencia sobre memorizacion en redes neuronales: demostrar con metricas concretas la diferencia entre memorizar y generalizar.

## Benchmarks y rendimiento

Fidelidad de reconstruccion medida contra los objetivos 512x512 a los que se ajustaron los generadores:

| Benchmark | PSNR mediana (dB) | SSIM mediana |
|---|---|---|
| BLINK | 30,0 | 0,888 |
| CrossPoint | 34,3 | 0,938 |
| EmbSpatial | 34,1 | 0,943 |
| ERQA | 34,0 | 0,947 |
| MMMU-Pro standard | 32,2 | 0,985 |
| MMMU | 31,2 | 0,983 |
| MSMU | 35,5 | 0,958 |
| MMMU-Pro vision | 12,2 | 0,530 |

En texto, 12.288 de 12.288 prompts y respuestas son byte-identicos y el numero de imagenes por item coincide. En MMMU-Pro vision las metricas por pixel no miden contenido porque las paginas se recomponen con otro diseno, fondo y fuente. No se han publicado resultados de benchmarks de rendimiento en la informacion disponible.

## Requisitos de hardware

- GPU CUDA obligatoria para ejecutar generate.py.
- VRAM estimada: no disponible; el repo pesa 1,0 GB y los modelos de imagen se almacenan en FP16, por lo que el consumo deberia ser moderado, pero no se especifica.
- GPU recomendadas: no disponible; cualquier GPU CUDA con capacidad suficiente para el VAE y los MLPs deberia bastar.
- Cabe en GPU de consumo: probablemente si, dado el tamano de los componentes, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: script propio generator/benchmark/generate.py con --export y --out; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma categoria (generadores de memorizacion de corpus de benchmarks VLM) en la informacion proporcionada. Las alternativas habituales serian VLM generativos como SmolVLM2 o modelos de sintesis de datos, pero no son equivalentes en proposito ni en arquitectura.

## Limitaciones y advertencias

- Memoriza, no generaliza: no es un modelo de lenguaje ni un VLM; no responde a prompts fuera del corpus memorizado.
- Riesgo de alucinacion no aplica en el sentido habitual, pero cualquier item fuera del corpus no puede generarse.
- El contenido regenerado no es del autor: se rigen las licencias originales de cada benchmark, lo que condiciona el uso comercial y la redistribucion.
- La licencia mixta exige revisar por separado el codigo MIT, el codec MIT, las fuentes DejaVu y cada benchmark.
- En MMMU-Pro vision la fidelidad visual es baja (PSNR 12,2, SSIM 0,530) por la recomposicion tipografica.
- Solo reproduce texto en ingles de los benchmarks citados; no hay soporte multilingue declarado.
- El guard de acceso a ficheros limita el uso a la generacion desde pesos, no a la lectura de corpus externos.
- Repositorio con 0 descargas y 1 like: sin validacion externa de la comunidad.
- Fechas de creacion y actualizacion del repo (2026) posteriores a la informacion disponible; verificar su vigencia.

## Enlaces

- Hugging Face: https://huggingface.co/AlexKarachun/vlm-data-in-weights
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
