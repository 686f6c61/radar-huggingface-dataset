# Erzeledon/Wan2.2-TI2V-5B

## Resumen

Wan2.2-TI2V-5B es un modelo de difusion para generacion de video a partir de texto e imagen (text-image-to-video) desarrollado por Wan (Wan-AI). Se trata de la variante de 5 000 millones de parametros de la familia Wan2.2, publicada el 28 de julio de 2025 junto con los modelos T2V-A14B e I2V-A14B. Esta replica concreta del repositorio ha sido subida por el usuario Erzeledon el 30 de diciembre de 2026, sin descargas ni valoraciones registradas.

El modelo resuelve la generacion de video en resolucion 720P a 24 fps tanto desde una descripcion textual como desde una imagen de entrada, empleando un VAE propio, el Wan2.2-VAE, con una tasa de compresion de 16x16x4. Segun la model card, puede ejecutarse en una unica GPU de consumo como la RTX 4090, lo que lo situa entre las opciones mas rapidas de 720P@24fps disponibles en abierto dentro de su categoria.

Su relevancia radica en que combina dos tareas (texto a video e imagen a video) en un solo checkpoint de 5B con licencia Apache 2.0, integracion con Diffusers, ComfyUI y ModelScope, y un coste de inferencia reducido frente a los modelos MoE de la misma familia (A14B), que requieren multiples GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para video con Wan2.2-VAE (compresion 16x16x4); familia Wan2.2 con arquitectura MoE en las variantes A14B/14B, no confirmada para la variante 5B |
| Parametros totales | 5B (segun denominacion TI2V-5B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato nativo safetensors; la model card no detalla variantes cuantizadas) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Wan2.2 introduce una arquitectura de mezcla de expertos (MoE) en modelos de difusion de video: los expertos especializados se activan a lo largo de distintos tramos del proceso de denoising, ampliando la capacidad total del modelo sin incrementar el coste computacional por paso. Esta innovacion aplica a las variantes A14B y 14B de la familia. La variante TI2V-5B combina texto e imagen como condicionamiento y emplea el Wan2.2-VAE con tasa de compresion 16x16x4, que es lo que permite resolver 720P a 24 fps con solo 5B de parametros.

En cuanto a datos, la model card indica que Wan2.2 se entrenó con un 65,6 % mas de imagenes y un 83,2 % mas de videos que Wan2.1, e incorpora datos esteticos curados con etiquetas detalladas de iluminacion, composicion, contraste y tono de color para permitir un control mas preciso del estilo cinematografico. No se especifica el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detallan tecnicas de decodificacion especulativa ni atencion lineal especificas para esta variante.

## Capacidades

- Generacion de video texto a video (T2V) e imagen a video (I2V) en un mismo checkpoint (TI2V).
- Salida a 720P y 24 fps.
- Control de estetica cinematografica mediante condicionamiento textual: iluminacion, composicion, contraste y tono de color.
- Generacion de movimiento complejo, con mejoras frente a Wan2.1 en generalizacion de movimientos, semantica y estetica.
- Multilingue en ingles (en) y chino (zh).
- Integracion con Diffusers, ComfyUI y ModelScope.
- No se documenta soporte de tool calling, function calling, agentes ni vision como entrada analitica (mas alla de la imagen de condicionamiento para I2V).

## Casos de uso

- Generacion de video publicitario a partir de un brief textual: el modelo produce clips 720P@24fps con control estetico (iluminacion, paleta) mediante prompts descriptivos, adecuado para pruebas rapidas de concepto en una RTX 4090.
- Animacion de imagenes fijas para redes sociales: usando la modalidad I2V, se convierte una imagen de producto o ilustracion en un video animado sin editar manualmente fotograma a fotograma.
- Prototipado de storyboards cinematograficos: los datos esteticos etiquetados permiten iterar rapido sobre estilo visual y composicion antes de produccion.
- Previsualizacion de efectos o motion graphics para produccion audiovisual: el modelo genera movimientos complejos que sirven como referencia para equipos de postproduccion.
- Creacion de contenido educativo o divulgativo: se generan secuencias explicativas en ingles o chino a partir de texto, con coste de inferencia bajo en hardware de consumo.
- Integracion en pipelines de video con Diffusers o ComfyUI: los flujos de trabajo se automatizan dentro de herramientas de generacion visual, aprovechando el empaquetado safetensors y la libreria wan2.2.
- Investigacion en modelos de difusion de video: el checkpoint 5B sirve como base para experimentos de fine-tuning o ablations academicas con una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Segun la model card, el modelo puede ejecutarse en una unica GPU de consumo como la RTX 4090. El tamano del repositorio es de 34,2 GB, por lo que se requiere espacio en disco equivalente.
- VRAM estimada: no disponible (no se detalla en la informacion proporcionada; el requisito de una 4090 implica, como minimo, capacidad de gama alta de consumo).
- GPUs recomendadas por el autor: RTX 4090 como minimo documentado; no se mencionan A100, H100 ni otras.
- Opciones de despliegue: Diffusers, ComfyUI, ModelScope; el repositorio incluye codigo de inferencia con torch >= 2.4.0. No se documentan vLLM, TGI, llama.cpp ni Ollama (el modelo es de difusion, no de texto autoregresivo).
- Latencia y throughput estimados: no disponibles (la model card afirma ser uno de los modelos 720P@24fps mas rapidos, sin cifras concretas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Wan2.2-TI2V-5B (este) | 5B | 720P @ 24 fps; texto e imagen a video | Apache 2.0 | Hugging Face, ModelScope | Ejecutable en RTX 4090 |
| Wan2.2-T2V-A14B | 14B (MoE, activos no disponibles) | 480P y 720P; texto a video | Apache 2.0 | Hugging Face, ModelScope | Requiere multiples GPU segun la card |
| Wan2.2-I2V-A14B | 14B (MoE, activos no disponibles) | 480P y 720P; imagen a video | Apache 2.0 | Hugging Face, ModelScope | Requiere multiples GPU segun la card |
| Wan2.1 | no disponible | no disponible | no disponible en la informacion | GitHub, Hugging Face | Predecesor; Wan2.2 usa +65,6 % imagenes y +83,2 % videos |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse con datos esteticos etiquetados, existe riesgo de sesgo hacia estilos dominantes en ese conjunto.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar contenido fisicamente incoherente o no fiel al prompt; no hay datos cuantitativos de evaluacion en la ficha.
- Limitaciones de contexto e idioma: solo se declaran ingles y chino; otros idiomas pueden degradar la calidad de la generacion.
- La variante TI2V-5B no confirma la arquitectura MoE descrita para la familia; las mejoras de eficiencia computacional de la card aplican a las variantes A14B/14B.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el repositorio de Erzeledon es una replica subida por un tercero con 0 descargas; para uso en produccion se recomienda verificar la procedencia y usar el repositorio oficial Wan-AI.
- Requisitos de produccion: el tamano de 34,2 GB y la necesidad de GPU de gama alta de consumo o superior condicionan el despliegue; no hay datos de latencia para dimensionar infraestructura.
- El texto de la model card en la informacion proporcionada esta truncado, por lo que pueden faltar secciones con requisitos o avisos adicionales del autor.

## Enlaces

- Repositorio en Hugging Face (replica): https://huggingface.co/Erzeledon/Wan2.2-TI2V-5B
- Repositorio oficial de Hugging Face: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Organizacion Wan-AI en Hugging Face: https://huggingface.co/Wan-AI/
- ModelScope del modelo: https://modelscope.cn/models/Wan-AI/Wan2.2-TI2V-5B
- Codigo en GitHub: https://github.com/Wan-Video/Wan2.2
- Informe tecnico (arXiv): https://arxiv.org/abs/2503.20314
- Blog de Wan: https://wan.video/welcome
- Sitio web de Wan: https://wan.video
- Discord de la comunidad: https://discord.gg/AKNgpMK4Yj
- Wan2.2-T2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Wan2.2-I2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Wan2.1 (GitHub): https://github.com/Wan-Video/Wan2.1
