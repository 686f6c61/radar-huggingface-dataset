# Arhaan13/Wan2.2-TI2V-5B

## Resumen

Wan2.2-TI2V-5B es un modelo de difusion para generacion de video desarrollado por Wan-AI (equipo vinculado a Alibaba). Forma parte de la familia Wan2.2, una actualizacion de los modelos fundacionales de video de Wan2.1, y se distribuye como un checkpoint de 5B parametros especializado en generacion texto-a-video e imagen-a-video (TI2V) a resolucion 720P y 24 fps. El repositorio aqui referenciado es una copia subida por el usuario Arhaan13 del checkpoint oficial Wan-AI/Wan2.2-TI2V-5B.

La innovacion principal de la familia Wan2.2 es la incorporacion de una arquitectura de mezcla de expertos (MoE) al proceso de difusion, separando el proceso de eliminacion de ruido entre expertos especializados por tramos de timestep, lo que amplia la capacidad del modelo sin incrementar el coste computacional. En el caso del modelo TI2V-5B, la innovacion clave es el VAE Wan2.2-VAE con ratio de compresion 16x16x4, que permite generar video 720P a 24 fps en una unica GPU de consumo como la RTX 4090.

El modelo es relevante porque ocupa un nicho poco cubierto: generacion de video de alta definicion con requisitos de hardware accesibles para el ambito academico y de prototipado industrial. Se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y cuenta con integracion en ComfyUI y Diffusers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion para video con VAE de alta compresion (Wan2.2-VAE, ratio 16x16x4); la familia Wan2.2 emplea MoE en los modelos A14B/14B, el TI2V-5B es un modelo denso de 5B |
| Parametros totales | 5B |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones de la comunidad no confirmadas) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria wan2.2, compatible con Diffusers y ComfyUI) |

## Arquitectura y entrenamiento

Wan2.2-TI2V-5B es un modelo de difusion para generacion de video que combina un VAE de alta compresion (Wan2.2-VAE, ratio 16x16x4) con un backbone de difusion de 5B parametros. La familia Wan2.2 introduce una arquitectura MoE que separa el proceso de eliminacion de ruido entre expertos especializados por tramos de timestep, manteniendo el coste computacional; el modelo TI2V-5B, segun la model card, es un modelo de 5B que soporta tanto texto-a-video como imagen-a-video a 720P y 24 fps.

En cuanto a datos de entrenamiento, la model card indica que Wan2.2 se entreno con un 65,6% mas de imagenes y un 83,2% mas de videos que Wan2.1, e incorpora datos esteticos curados con etiquetas detalladas de iluminacion, composicion, contraste y tono de color para permitir un control estilistico cinematografico. No se especifica en la informacion disponible el numero exacto de tokens o horas de video, ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable es el VAE de alta compresion, que reduce el coste computacional lo suficiente para ejecutar generacion 720P@24fps en una GPU de consumo.

## Capacidades

- Generacion de video a partir de texto (text-to-video) a resolucion 720P y 24 fps.
- Generacion de video a partir de una imagen de entrada (image-to-video) a 720P y 24 fps.
- Generacion hibrida texto-imagen-a-video (TI2V) en un unico modelo.
- Control estilistico cinematografico mediante datos esteticos etiquetados (iluminacion, composicion, contraste, tono de color).
- Generacion de movimiento complejo, con mejor generalizacion en movimientos, semantica y estetica respecto a Wan2.1.
- Soporte de los idiomas ingles y chino en los prompts.
- Integracion con ComfyUI y Diffusers para flujos de trabajo de generacion.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, audio ni vision mas alla de la imagen de entrada para I2V.

## Casos de uso

- Prototipado de video publicitario: el modelo genera clips 720P@24fps a partir de prompts de texto, lo que permite iterar conceptos creativos con control de iluminacion y composicion antes de producir con equipos profesionales.
- Animacion de imagenes de producto: mediante image-to-video, un e-commerce puede convertir fotos de catalogo en clips cortos en movimiento para fichas de producto, con coste de hardware contenido (una RTX 4090).
- Generacion de material para redes sociales: creacion de clips verticales u horizontales a 720P con estilos cinematograficos etiquetados, adecuado para equipos de marketing que necesitan volumen sin depender de estudios externos.
- Investigacion academica en generacion de video: el modelo cabe en una GPU de consumo, lo que permite a grupos con presupuesto limitado experimentar con difusion de video, fine-tuning y evaluacion de tecnicas de compresion VAE.
- Previsualizacion en produccion audiovisual (previsualizacion o animatica): generar planos de referencia a partir de guiones o storyboards para validar encuadres y ritmo antes del rodaje.
- Creacion de contenido educativo y divulgativo: clips explicativos generados desde texto o desde una imagen de referencia, con soporte de prompts en ingles y chino para audiencias internacionales.
- Desarrollo de pipelines en ComfyUI: integracion del modelo en flujos nodales para automatizar la generacion por lotes de variaciones de video con parametros esteticos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la model card afirma que el modelo se ejecuta en una unica GPU de consumo como la RTX 4090 (24 GB de VRAM) para generacion 720P@24fps.
- GPU recomendadas: RTX 4090 (caso confirmado por el autor); para los modelos A14B/14B de la familia se menciona inferencia multi-GPU, pero para el TI2V-5B no se detalla configuracion multi-GPU.
- Cabe en GPU de consumo: si, segun la model card, en tarjetas de la clase RTX 4090.
- Opciones de despliegue: repositorio oficial Wan-Video/Wan2.2 (script de inferencia con torch >= 2.4.0), integracion en Diffusers, integracion en ComfyUI, descarga via huggingface-cli o modelscope-cli.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card lo describe como uno de los modelos 720P@24fps mas rapidos disponibles, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / fps | Contexto / modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-TI2V-5B | 5B | 720P @ 24 fps | T2V + I2V | Apache 2.0 | Hugging Face, ModelScope, ComfyUI, Diffusers |
| Wan2.2-T2V-A14B | 14B (MoE, A14B) | 480P y 720P | T2V | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.2-I2V-A14B | 14B (MoE, A14B) | 480P y 720P | I2V | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.1 | no disponible | no disponible | T2V / I2V | no disponible | Hugging Face (GitHub Wan-Video/Wan2.1) |

La comparativa se limita a la propia familia Wan porque la informacion proporcionada no incluye datos de benchmarks ni especificaciones de modelos competidores de otros desarrolladores.

## Limitaciones y advertencias

- El repositorio referenciado (Arhaan13/Wan2.2-TI2V-5B) es una copia no oficial subida por un tercero; para produccion conviene usar el checkpoint oficial Wan-AI/Wan2.2-TI2V-5B.
- Sesgos conocidos: no se documentan en la informacion disponible; como modelo entrenado con datos web a gran escala, es previsible que herede sesgos de representacion, pero no hay confirmacion en la model card.
- Riesgo de alucinacion visual: no cuantificado en la informacion disponible; los modelos de difusion de video pueden generar artefactos de movimiento, incoherencias temporales o detalles fisicamente implausibles.
- Limitaciones de idioma: los prompts solo estan soportados en ingles y chino; no se garantiza un rendimiento equivalente en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los componentes derivados (VAE, tokenizer) y de los datasets de entrenamiento, no detalladas en la informacion disponible.
- Requisitos de hardware: aunque cabe en una RTX 4090, la generacion 720P@24fps sigue siendo intensiva en VRAM; no se especifican requisitos minimos ni tiempos de generacion.
- No se dispone de informacion sobre cuantizaciones oficiales ni sobre el impacto de estas en la calidad del video generado.

## Enlaces

- Repositorio en Hugging Face (copia): https://huggingface.co/Arhaan13/Wan2.2-TI2V-5B
- Checkpoint oficial: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Organizacion Wan-AI en Hugging Face: https://huggingface.co/Wan-AI/
- Repositorio GitHub: https://github.com/Wan-Video/Wan2.2
- Informe tecnico (arXiv): https://arxiv.org/abs/2503.20314
- Sitio web oficial: https://wan.video
- Blog: https://wan.video/welcome
- ModelScope: https://modelscope.cn/organization/Wan-AI
- Discord: https://discord.gg/AKNgpMK4Yj
