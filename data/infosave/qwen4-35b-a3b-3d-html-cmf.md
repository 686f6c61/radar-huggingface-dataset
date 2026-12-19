# infosave/Qwen4-35B-A3B-3D-HTML-cmf

## Resumen

Qwen4-35B-A3B-3D-HTML-cmf es un ajuste fino (finetune) del modelo MoE Qwen/Qwen4-35B-A3B, publicado por el usuario infosave, que incorpora una habilidad especifica de generacion de escenas 3D en un unico archivo HTML autocontenido: marcado, estilos y codigo three.js/WebGL, con las librerias cargadas desde CDN. El modelo base es un transformer de mezcla de expertos con 256 expertos por capa, de los cuales 8 se activan por token, distribuidos en 40 capas.

La "habilidad" 3D se implementa como un conjunto de multiplicadores (22 MB, 5,26 millones de parametros) plegados sobre los pesos del modelo base mediante el metodo DTG-MA de la herramienta cortiq, sin reentrenar los pesos ni el router de expertos. El modelo esta pensado para generar paginas interactivas (escenas, juegos, visualizaciones) a partir de una descripcion en lenguaje natural, y se distribuye en formato propietario CMF con cuantizaciones `q4tp` y `q8_2f`.

Es relevante porque demuestra un enfoque de adaptacion de bajo coste (skill de 22 MB sobre un MoE de 35B) orientado a una tarea muy concreta de generacion de codigo front-end 3D, con resultados medidos sobre prompts no vistos en entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (256 expertos por capa, 8 activos por token, 40 capas) |
| Parametros totales | 35B (segun denominacion del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun denominacion del modelo base) |
| Longitud de contexto | No disponible de forma explicita; los registros de entrenamiento llegan a 32.768 tokens y se recomienda `-n 32768` |
| Tipos de cuantizacion | `q4tp` y `q8_2f` (formato CMF) |
| Idiomas soportados | Ingles (en), ruso (ru), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (formato propio de cortiq); repo de 89,4 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos con 256 expertos por capa y 8 activos por token en 40 capas. El ajuste no modifica los pesos del modelo base ni su router: la habilidad 3D se materializa como 5,26 millones de multiplicadores (un multiplicador por cada neurona de cada experto en las 40 capas, 22 MB en total) que se pliegan sobre los pesos existentes. Este procedimiento se denomina DTG-MA y se implementa en la herramienta cortiq.

El entrenamiento de la habilidad se realizo con registros completos de hasta 32.768 tokens en una unica GPU RTX PRO 6000 (96 GB). El modelo se entreno con un system prompt especifico (incluido en el repositorio como `system_prompt.txt`) y sin modo de razonamiento, por lo que la inferencia debe ejecutarse con `--system` y `--no-think`. No se detallan en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de paginas HTML autocontenidas con marcado, estilos y codigo three.js/WebGL en un solo archivo, cargando librerias desde CDN.
- Generacion de escenas 3D interactivas: objetos, animaciones, camaras controladas por raton, particulas, fisicas basicas.
- Generacion de juegos sencillos y visualizaciones a partir de descripciones en lenguaje natural.
- Produccion de interfaces disenadas (pantalla de inicio, panel de ajustes, etiquetas) en el estilo de los datos de entrenamiento.
- Generacion de codigo en general (el modelo base es de codigo; el finetune especializa en HTML/three.js).
- Soporte multilingue limitado a ingles, ruso y chino segun los metadatos del modelo.
- Modo de razonamiento no recomendado: el modelo fue entrenado sin etiquetas think y debe ejecutarse con `--no-think`.
- No se documentan capacidades de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion automatica de escenas 3D para prototipado rapido: a partir de una descripcion ("acuario con peces que huyen del cursor y burbujas"), el modelo produce un HTML completo que se puede abrir directamente en el navegador para evaluar la idea.
- Creacion de minijuegos web autocontenidos: el modelo genera juegos como Hill Climb Racing o billar en un unico archivo, util para demos, prototipos o contenido educativo sin dependencias de build.
- Visualizaciones interactivas para documentacion tecnica: el modelo puede producir paginas con three.js que ilustren conceptos (mecanismos, maquinas de Rube Goldberg, estructuras) para incrustar en blogs o documentacion.
- Generacion de escenarios para pruebas de renderizado y WebGL: los HTML producidos sirven como casos de prueba para validar pipelines de render, shaders o compatibilidad de navegadores.
- Contenido creativo y educativo: escenas como "un gato en la ciudad" o "un mundo submarino" permiten generar material visual interactivo para aulas o presentaciones.
- Integracion en pipelines de generacion de contenido web: el modelo puede alimentar un flujo que reciba una descripcion y devuelva un HTML listo para servir, con la ventaja de que el resultado es autocontenido y facil de versionar.
- Evaluacion de modelos de codigo en tareas 3D: el modelo y sus ejemplos sirven como referencia para comparar la calidad de generacion de codigo three.js entre modelos MoE.

## Benchmarks y rendimiento

Resultados sobre 16 prompts no vistos en entrenamiento (evaluacion en Chromium sin GPU, SwiftShader, captura a los 8 segundos en ventana 1280x800; se considera que una pagina funciona si no hay errores de JavaScript en consola y la captura muestra una imagen; no se probo interactividad):

| Metrica | Base | Con la habilidad |
|---|---|---|
| Paginas funcionales (de 16) | 8 | 11 |
| Paginas corregidas respecto al base | - | 5 |
| Paginas rotas respecto al base | - | 2 |

Perplejidad de las respuestas de referencia en registros no vistos (16 registros de hasta 32.768 tokens, 288 mil tokens de respuesta):

| Archivo | Perplejidad base | Perplejidad con habilidad |
|---|---|---|
| `q4tp` | 1.574 | 1.537 |
| `q8_2f` | 1.562 | 1.526 |

Rendimiento de decodificacion en una RTX PRO 6000 (96 GB): 157 tok/s con `q4tp` y 117 tok/s con `q8_2f`, para respuestas de 9.342 a 13.426 tokens.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 89,4 GB y el modelo base es de 35B parametros, por lo que la inferencia en `q4tp` requiere aproximadamente 20-25 GB de VRAM y en `q8_2f` alrededor de 35-40 GB, segun el tamano de los archivos CMF (no confirmado en la informacion).
- GPU recomendadas: RTX PRO 6000 (96 GB) es la tarjeta usada para entrenamiento y para las mediciones de rendimiento; se espera que funcione en GPUs de 24 GB o mas con `q4tp`.
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090 (24 GB) con `q4tp`, aunque no se documenta en la informacion disponible.
- Opciones de despliegue: `cortiq-cli` con `cargo install cortiq-cli --features cuda` (NVIDIA) o sin la feature para CPU, Vulkan y Apple Metal; hay builds para Linux, macOS y Windows en la pagina de releases del repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 157 tok/s (`q4tp`) y 117 tok/s (`q8_2f`) en RTX PRO 6000; el modelo genera paginas de 9.342 a 13.426 tokens y escenas grandes pueden llegar a 25 mil tokens, por lo que se recomienda `-n 32768`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-3D-HTML-cmf | 35B totales / 3B activos (MoE) | Hasta 32.768 tokens en entrenamiento | Finetune con skill 3D HTML (three.js) | Apache 2.0 | Hugging Face, formato CMF |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (MoE) | No disponible | Modelo base generalista de codigo y texto | Apache 2.0 | Hugging Face |
| Alternativas de generacion de codigo 3D/HTML | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La habilidad 3D mejora la tasa de paginas funcionales (11 frente a 8 de 16) pero tambien rompe 2 paginas que el base resolvia correctamente (billar y construccion de pixeles), por lo que no hay garantia de mejora uniforme.
- El modelo debe ejecutarse con el system prompt incluido en el repositorio y con `--no-think`; usarlo fuera de esas condiciones puede degradar los resultados.
- La evaluacion no probo interactividad (teclado, raton); solo se verifico ausencia de errores de JavaScript y presencia de imagen a los 8 segundos.
- Riesgo de alucinacion en APIs de three.js y en logica de juego; se observo al menos un error de orden de declaracion en el ejemplo de billar.
- Idiomas limitados a ingles, ruso y chino segun los metadatos; no se documenta soporte para castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el formato CMF y la herramienta cortiq son especificos del autor y no se documenta compatibilidad con otros runtimes.
- El formato CMF no es estandar (safetensors, GGUF); la portabilidad a otros motores de inferencia no esta disponible.
- La informacion sobre VRAM, latencia en otras GPUs y comportamiento en contextos distintos de 32.768 tokens no esta disponible.

## Enlaces

- Hugging Face: https://huggingface.co/infosave/Qwen4-35B-A3B-3D-HTML-cmf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio cortiq/cmf: https://github.com/infosave2007/cmf
- Releases de cortiq: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
- Ejemplos de paginas generadas: https://huggingface.co/infosave/Qwen4-35B-A3B-3D-HTML-cmf/tree/main/examples
- README en ruso: https://huggingface.co/infosave/Qwen4-35B-A3B-3D-HTML-cmf/blob/main/README.ru.md
- README en chino: https://huggingface.co/infosave/Qwen4-35B-A3B-3D-HTML-cmf/blob/main/README.zh.md
