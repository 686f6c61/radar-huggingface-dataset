# LocalMuseAI/mlx-moss-image-turbo-edit-4bit

## Resumen

mlx-moss-image-turbo-edit-4bit es un paquete de conversion independiente de MOSS-Image orientado a generacion de imagen a partir de texto y edicion de imagen por instruccion, publicado por LocalMuseAI y ejecutable en Apple Silicon mediante el runtime Swift MLX de LocalMuse. El paquete combina un transformer DiT de 5B parametros cuantizado a INT4 con un codificador de texto Qwen3.5, un VAE en FP32 y dos adaptadores LoRA de rango 64 (uno de destilacion en 4 pasos y otro de edicion) que se mantienen separados del transformer cuantizado.

La relevancia practica del modelo reside en que reduce la generacion y la edicion de imagenes a cuatro pasos Euler con guidance 1 y lote 1, lo que permite ejecutar ambos flujos de forma local en hardware Apple Silicon sin depender de servicios en la nube. El repositorio ocupa 8,3 GB y se distribuye en formato safetensors con cuantizacion affine INT4 de grupo 64 para las matrices principales.

No se dispone de informacion sobre licencia del paquete completo, idiomas soportados ni resultados de benchmarks en la documentacion proporcionada; el aviso de atribucion menciona terminos Apache-2.0 aplicables a componentes identificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer DiT (5B) para difusion + codificador de texto Qwen3.5 + VAE; adaptadores LoRA de rango 64 |
| Parametros totales | 5B en el DiT (el resto de componentes no se detalla) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 affine con grupo de 64 para matrices principales del DiT y del codificador de texto; VAE en FP32; adaptadores en BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible para el paquete; Apache-2.0 para componentes identificados segun NOTICE/LICENSE |
| Formato de pesos | safetensors (MLX), con runtime_config.json version 2 del formato mossImage5B4Bit y editAdapter separado |

## Arquitectura y entrenamiento

El modelo se basa en un transformer DiT de 5B parametros para difusion, acompanado de un codificador de texto Qwen3.5 y un VAE cuyas estadisticas latentes y modulos de codificacion/decodificacion permanecen en FP32. Las matrices principales del DiT y del codificador de texto se cuantizan a INT4 affine con grupo de 64. Sobre el transformer se aplican dos adaptadores LoRA de rango 64 en BF16, mantenidos fuera del transformer cuantizado: el adaptador de destilacion de 4 pasos de lvladikov (60K) con fuerza 1, y el adaptador MOSS-Image-Edit de chinoll con fuerza 1 para el flujo de edicion.

El muestreo utiliza cuatro pasos Euler, el schedule de MOSS con shift 5, guidance 1 y lote 1. En edicion, la imagen original condiciona la generacion mediante un flujo de referencia limpio en tiempo cero; no existe mascara de preservacion de pixeles ni control de fuerza de denoising. El relleno por replicacion de borde hasta una rejilla de 16 pixeles es interno y las filas y columnas extra se eliminan en la salida. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de imagen a partir de texto (text-to-image) en resoluciones 1024 x 1024 y 896 x 1152.
- Edicion de imagen por instruccion (image-to-image) con una unica imagen de referencia.
- Ajuste de la imagen de referencia al lado mayor de 1024 pixeles, conservando la relacion de aspecto orientada y manteniendo las fuentes pequenas a tamano nativo.
- Muestreo rapido en cuatro pasos Euler con shift 5 y guidance 1.
- Ejecucion local en Apple Silicon mediante el runtime Swift MLX de LocalMuse.
- Integracion mediante el perfil de catalogo mossImage5B4BitEdit y los nueve archivos de manifest.json.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada adicional ni modo thinking.

## Casos de uso

- Edicion fotografica local en macOS: el modelo permite aplicar instrucciones en lenguaje natural sobre una imagen de referencia ajustada a 1024 pixeles de lado mayor, con cuatro pasos de muestreo, lo que resulta adecuado para flujos de retoque en aplicaciones de escritorio sin conexion.
- Generacion de ilustraciones y assets a 1024 x 1024: el soporte de text-to-image con resolucion fija y lote 1 encaja en la produccion de imagenes individuales para prototipos, documentacion o contenido editorial.
- Generacion en formato vertical 896 x 1152: la resolucion alternativa permite producir imagenes con relacion de aspecto cercana a 3:4 para portadas, tarjetas o publicaciones.
- Prototipado de pipelines de difusion en Apple Silicon: al estar empaquetado con runtime_config.json y manifest.json, sirve para validar el formato mossImage5B4Bit version 2 y el manejo de adaptadores separados antes de integrar el flujo en una aplicacion mayor.
- Pruebas de edicion por instruccion en investigacion: el flujo de referencia limpia en tiempo cero con rejilla de 16 pixeles y sin mascara de preservacion permite estudiar el comportamiento de ediciones que alteran contraste, detalles finos y colores fuera del area solicitada.
- Evaluacion de cuantizacion INT4 en difusion: la combinacion de DiT INT4, VAE FP32 y adaptadores BF16 permite medir el impacto de la cuantizacion affine de grupo 64 sobre la calidad de generacion y edicion en hardware de consumo.
- Demostraciones offline en dispositivos Apple: el runtime Swift MLX y el tamano de 8,3 GB del repositorio facilitan desplegar una demo local de generacion y edicion sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 8,3 GB; con el DiT de 5B en INT4, el codificador de texto Qwen3.5 en INT4, el VAE en FP32 y dos adaptadores LoRA en BF16, se requiere memoria unificada suficiente para cargar todos los componentes, aunque no se proporciona una cifra oficial.
- GPU recomendadas: hardware Apple Silicon con runtime Swift MLX; no se especifican modelos concretos de chip ni cantidad minima de memoria unificada.
- Cabe en GPU de consumo: si, en equipos Apple Silicon, segun el diseno del paquete (tag apple-silicon); no se indica compatibilidad con GPU NVIDIA.
- Opciones de despliegue: runtime Swift MLX de LocalMuse con el perfil de catalogo mossImage5B4BitEdit; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el muestreo se limita a cuatro pasos Euler con lote 1.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, el paquete deriva de OpenMOSS-Team/MOSS-Image-SFT y de los adaptadores lvladikov/MOSS-SFT-Distill-4step-LoRA y chinoll/Moss-Image-Edit, que constituyen los modelos base directos frente a los que se podria comparar.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mlx-moss-image-turbo-edit-4bit | 5B DiT (INT4) | no disponible | no disponible | no disponible (componentes Apache-2.0) | Hugging Face, MLX |
| OpenMOSS-Team/MOSS-Image-SFT | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| lvladikov/MOSS-SFT-Distill-4step-LoRA | LoRA rango 64 | no disponible | no disponible | no disponible | Hugging Face |
| chinoll/Moss-Image-Edit | LoRA rango 64 | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- La edicion puede modificar contraste, detalles finos y colores fuera del area solicitada, ya que no hay mascara de preservacion de pixeles ni control de fuerza de denoising.
- La imagen de referencia debe ajustarse a un lado mayor de 1024 pixeles; las fuentes mayores deben reescalarse y las menores se mantienen a tamano nativo.
- El muestreo esta fijado a cuatro pasos Euler, shift 5, guidance 1 y lote 1, lo que limita el ajuste fino de calidad frente a otros schedules.
- La cuantizacion INT4 affine de grupo 64 en el DiT y el codificador de texto puede introducir perdida de calidad respecto a los pesos originales en BF16/FP32; no se aportan metricas que lo cuantifiquen.
- La licencia del paquete no esta disponible; solo se indica Apache-2.0 para componentes identificados, por lo que el uso comercial requiere verificar LICENSE y NOTICE.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinacion; al ser un modelo de difusion, el riesgo relevante es la fidelidad visual y la adherencia a la instruccion, no la alucinacion textual.
- El paquete esta orientado exclusivamente a Apple Silicon con el runtime Swift MLX de LocalMuse; no se documenta soporte para otras plataformas.
- Es una conversion independiente de LocalMuse, no una publicacion oficial de OpenMOSS-Team.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LocalMuseAI/mlx-moss-image-turbo-edit-4bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Adaptador de destilacion en 4 pasos: https://huggingface.co/lvladikov/MOSS-SFT-Distill-4step-LoRA
- Adaptador de edicion: https://huggingface.co/chinoll/Moss-Image-Edit
- Archivos referenciados en el repositorio: manifest.json, runtime_config.json, sources.json, NOTICE, LICENSE (dentro del repositorio de Hugging Face)
