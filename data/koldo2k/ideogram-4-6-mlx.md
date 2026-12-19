# koldo2k/ideogram-4.6-mlx

## Resumen

`koldo2k/ideogram-4.6-mlx` es un port comunitario a MLX del modelo de generacion y edicion de imagenes Ideogram 4.6 dev, desarrollado por el usuario koldo2k para ejecutarse en Apple Silicon. No distribuye pesos: el repositorio contiene unicamente codigo que carga los pesos oficiales fp8 de `ideogram-ai/Ideogram-4.6-dev-fp8`, los desquantiza y los recuantiza a int8 en MLX, integrándose como `conditional_transformer` en el pipeline oficial de Ideogram.

El componente clave es un transformer DiT de 9.3B de parametros reimplementado en MLX con atencion por chunks de consulta, que segun el autor ofrece aproximadamente 1.6x mas velocidad que el pipeline stock de PyTorch sobre MPS (23.2 s frente a 37.1 s para 1024x1024 en 12 pasos) y habilita resoluciones de hasta 4096x4096 mediante decodificacion VAE por tiles. Es relevante porque permite ejecutar localmente un modelo de difusion de gran tamano en Macs con memoria unificada, algo que el pipeline oficial no consigue a 4K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de 9.3B, reimplementado en MLX |
| Parametros totales | 9.3B (transformer) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image/image-to-image) |
| Tipos de cuantizacion | int8 por defecto; int4 y bf16 opcionales |
| Idiomas soportados | no disponible |
| Licencia | Codigo: Apache-2.0. Pesos: Ideogram Non-Commercial Model Agreement |
| Formato de pesos | Pesos oficiales fp8 de `ideogram-ai/Ideogram-4.6-dev-fp8`, convertidos a int8 MLX en carga |

## Arquitectura y entrenamiento

El modelo base es Ideogram 4.6 dev, un diffusion transformer (DiT) de 9.3B de parametros que combina un text encoder, un VAE y un scheduler del pipeline oficial. Este repositorio no reentrena ni modifica el modelo: sustituye el transformer por una implementacion en MLX que carga los pesos fp8 oficiales, los desquantiza y los recuantiza a int8. El text encoder, el VAE, el scheduler y el manejo de imagenes de referencia permanecen como codigo oficial de Ideogram.

La innovacion tecnica principal es la atencion por chunks de consulta (`query-chunked attention`), necesaria porque MLX no dispone de atencion fusionada para `head_dim` 256; sin chunking, una imagen 4K requeriria una matriz de scores de 157 GB. El autor indica que el resultado coincide exactamente con la atencion completa. Ademas, `decode_tiled.py` implementa una decodificacion VAE exacta por tiras horizontales con halo de 1 fila, manteniendo las activaciones en RAM de CPU y ejecutando las convoluciones en GPU, con un error maximo de aproximadamente 1e-6 respecto a la decodificacion completa. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto a imagen (text-to-image) con captions en formato JSON.
- Edicion de imagen (image-to-image) mediante el formato `instruction_caption` de Ideogram, con la imagen fuente como referencia.
- Ediciones encadenadas (flipbook): cada resultado se realimenta como referencia para el siguiente paso, permitiendo animaciones frame a frame.
- Resoluciones hasta 4096x4096 mediante modo `--latent-only` y decodificacion por tiles.
- Modo de edicion con imagenes de referencia redimensionadas a multiplos de 32.
- No se documenta soporte de tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Generacion de imagenes artisticas de alta resolucion en local: con `--latent-only` y `decode_tiled.py` se pueden producir imagenes 4096x4096 en aproximadamente 26 minutos de difusion mas 50 s de VAE, util para ilustracion o material grafico que no puede salir a servicios en la nube.
- Edicion iterativa de disenos graficos: el formato `instruction_caption` permite cambiar condiciones de iluminacion, estilo o elementos de un poster manteniendo la composicion, con tiempos de aproximadamente 48 s a 1024x1536.
- Creacion de animaciones sencillas por encadenamiento de ediciones: alimentando cada fotograma como referencia del siguiente se obtienen secuencias tipo flipbook (10 ediciones a 768x768, unos 16 s de generacion por fotograma).
- Prototipado rapido de conceptos visuales en Mac: a 1024x1024 en 12 pasos el modelo tarda 23.2 s, lo que permite iterar sobre prompts y seeds en un flujo de trabajo local sin depender de APIs.
- Flujos de trabajo con privacidad de datos: al ejecutarse completamente en local sobre Apple Silicon, es adecuado para equipos que no pueden enviar imagenes o prompts a servicios externos.
- Generacion de material de referencia para pipelines de diseno: combinando 2048x2048 con un upscaler externo se obtiene una relacion calidad/tiempo mejor que generar directamente a 4K, segun el propio autor.

## Benchmarks y rendimiento

Datos de rendimiento publicados por el autor en un Mac Studio M5 Max con 128 GB de memoria unificada:

| Tarea | Pipeline stock (MPS) | Este repositorio (MLX int8) |
|---|---|---|
| 1024x1024, 12 pasos | 37.1 s (2.90 s/paso) | 23.2 s (1.69 s/paso) |
| Edicion 832x480 | 17.2 s | 10.3 s |
| 2048x2048 | no medido | ~2.5 min |
| 4096x4096 | falla en decodificacion VAE (pide buffer de 128 GiB) | ~26 min difusion + ~50 s VAE |

No se han publicado resultados de benchmarks de calidad (FID, CLIP score, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware de referencia del autor: Mac Studio M5 Max con 128 GB de memoria unificada.
- Tiempo de carga del modelo: 75-110 s.
- Para 4096x4096 se requiere un Mac con abundante memoria unificada; el autor lo probo con 128 GB.
- No se especifica VRAM minima para resoluciones menores; el transformer es de 9.3B en int8, por lo que se necesita memoria unificada suficiente para pesos, activaciones y VAE.
- Opciones de despliegue: exclusivamente MLX sobre Apple Silicon mediante `generate.py` y `decode_tiled.py`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (1.69 s por paso a 1024x1024 en 12 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ideogram 4.6 dev (oficial, PyTorch/MPS) | 9.3B DiT | hasta 4096x4096 (VAE falla a 4K en MPS) | Ideogram Non-Commercial | Pesos fp8 en Hugging Face |
| koldo2k/ideogram-4.6-mlx (este) | 9.3B DiT en int8 MLX | hasta 4096x4096 con decodificacion por tiles | Codigo Apache-2.0; pesos Non-Commercial | Solo codigo, sin pesos |
| Otros modelos text-to-image de 9B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio no incluye pesos: es necesario descargar `ideogram-ai/Ideogram-4.6-dev-fp8` y aceptar la licencia de Ideogram.
- La licencia de los pesos es la Ideogram Non-Commercial Model Agreement, por lo que el uso comercial de las imagenes generadas requiere revisar dichos terminos; el codigo del repositorio es Apache-2.0.
- A 4096x4096 el modelo a veces repite detalles de fondo porque fue entrenado a resoluciones menores; el autor recomienda 2048 mas un upscaler para la mayoria de usos.
- Las ediciones con instrucciones debiles suelen devolver imagenes casi identicas; conviene describir el cambio de forma enfatica y probar 2 seeds.
- En ediciones encadenadas, saltos grandes entre pasos hacen que la escena derive; hay que mantener cambios pequenos y explicitar en el caption lo que debe permanecer.
- Los captions en JSON deben evitar combinar ajustes de foto con `art_style` en `style_description`, o el verificador de captions los rechaza.
- Exclusivo para Apple Silicon con MLX; no es ejecutable en GPUs NVIDIA ni en CPU convencional.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/koldo2k/ideogram-4.6-mlx
- Pesos oficiales: https://huggingface.co/ideogram-ai/Ideogram-4.6-dev-fp8
- Codigo oficial de Ideogram: https://github.com/ideogram-oss/ideogram4.6
- Licencia de los pesos: https://github.com/ideogram-oss/ideogram4.6/blob/main/model_licenses/LICENSE-IDEOGRAM-4-6-NON-COMMERCIAL
