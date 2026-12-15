# amd/SSD-1B_m1.0_npu

## Resumen

SSD-1B_m1.0_npu es una variante cuantizada y preparada para ONNX del modelo de difusion SSD-1B (Segmind Stable Diffusion 1B), publicada por AMD bajo el identificador amd/SSD-1B_m1.0_npu. Se trata de un modelo texto-a-imagen destilado a partir de SDXL, con aproximadamente 1.300 millones de parametros, disenado para reducir el coste computacional de la generacion de imagenes manteniendo la calidad del modelo base. La variante m1.0_npu apunta a ejecucion en aceleradores NPU de AMD (Ryzen AI) mediante cuantizacion y exportacion a ONNX.

El modelo resuelve el problema de desplegar generacion de imagenes de calidad SDXL en hardware de consumo o en plataformas con NPU integrada, donde un SDXL completo (unos 2.600 millones de parametros UNet) resulta demasiado pesado. Al estar distribuido en ONNX y cuantizado, permite inferencia local en equipos con Ryzen AI sin depender de GPUs dedicadas de gran VRAM. La relevancia actual radica en la tendencia a ejecutar modelos generativos en el dispositivo (on-device) y en el ecosistema de herramientas de AMD para IA en PC.

El repositorio tiene un tamano de 21,8 GB, esta restringido (gated, requiere aceptar condiciones en Hugging Face), soporta unicamente ingles como idioma declarado y se publica bajo licencia Apache 2.0. La informacion disponible sobre esta variante concreta es limitada: no se detallan hiperparametros de cuantizacion, versiones de ONNX Runtime ni resultados de benchmarks especificos para la NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion latente (destilado de SDXL) con encoder de texto CLIP, exportado a ONNX |
| Parametros totales | Aproximadamente 1.300 millones (SSD-1B); desglose exacto por componente no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo texto-a-imagen; longitud de prompt limitada por el tokenizador CLIP, 77 tokens por defecto) |
| Tipos de cuantizacion | Cuantizacion para NPU Ryzen AI (esquema concreto no disponible); el repo incluye pesos ONNX cuantizados |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (cuantizado para NPU) |

## Arquitectura y entrenamiento

SSD-1B es un modelo de difusion latente derivado de SDXL mediante destilacion, que reduce el UNet de aproximadamente 2.600 millones de parametros a unos 1.300 millones. Mantiene el pipeline estandar de Stable Diffusion: un encoder de texto CLIP que condiciona la generacion, un UNet que realiza el proceso de denoising en el espacio latente y un VAE que decodifica el latente a imagen. La destilacion permite reducir el numero de pasos de inferencia y el coste por paso respecto a SDXL.

La variante m1.0_npu anade un proceso de exportacion a ONNX y cuantizacion orientada a la NPU de Ryzen AI, de modo que el pipeline pueda ejecutarse sobre el motor de inferencia de AMD en lugar de una GPU. No se dispone en la informacion proporcionada de detalles sobre el dataset de destilacion, el numero de imagenes utilizadas, ni sobre si se aplico RLHF, DPO o ajuste fino adicional en esta variante. Tampoco se especifican las tecnicas exactas de cuantizacion (por ejemplo, INT8 o INT16 por capa) ni la version de ONNX Runtime / Vitis AI EP empleada.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) en ingles.
- Pipeline compatible con stable-diffusion-diffusers, lo que facilita integracion en flujos existentes de Hugging Face Diffusers.
- Inferencia en NPU de AMD (Ryzen AI) mediante ONNX, ademas de ejecucion potencial en CPU/GPU segun el runtime disponible.
- Modelo destilado que reduce el numero de pasos de inferencia respecto a SDXL.
- No dispone de soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, vision de entrada, audio ni capacidades multimodales de entrada.
- Capacidad multilingue limitada al ingles declarado.

## Casos de uso

- Generacion de imagenes en local en portatiles y equipos de sobremesa con Ryzen AI: al estar exportado a ONNX y cuantizado para NPU, permite crear ilustraciones y assets sin GPU dedicada, aprovechando el acelerador integrado del procesador.
- Prototipado rapido de conceptos visuales en diseno: el modelo destilado reduce el tiempo por imagen frente a SDXL, lo que agiliza iteraciones de bocetos y variaciones de estilo en fases tempranas.
- Creacion de assets para videojuegos y aplicaciones: generacion de iconos, texturas y fondos en pipelines de contenido, con la ventaja de ejecucion local y sin coste por API.
- Automatizacion de contenido para marketing: generacion por lotes de imagenes ilustrativas para redes sociales o blogs mediante scripts que invocan el pipeline ONNX, con control de prompts y semillas.
- Integracion en aplicaciones de escritorio con privacidad: al ejecutarse en el dispositivo, las prompts y las imagenes no salen del equipo, lo que resulta adecuado para entornos con requisitos de confidencialidad.
- Generacion de imagenes en entornos con recursos limitados o sin conexion: el modelo cuantizado y de menor tamano que SDXL permite desplegar generacion de imagenes en equipos con poca VRAM o en escenarios offline.
- Investigacion en eficiencia de modelos de difusion: sirve como base para estudiar el impacto de la cuantizacion y la exportacion ONNX en la calidad de imagen y la latencia sobre NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas comparativas (FID, CLIP score, latencia en NPU) para esta variante concreta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para la variante cuantizada; para SSD-1B en precision completa se estima un consumo del orden de 6-8 GB, reducible con cuantizacion.
- GPU recomendadas: no especificadas para esta variante; el objetivo declarado es la NPU de Ryzen AI. En GPU, se esperaria soporte en tarjetas consumer de gama media (por ejemplo, RTX 3060 o superiores) si se ejecuta el modelo sin la ruta NPU.
- Cabe en GPU consumer: si, previsiblemente en GPUs con 6-8 GB de VRAM o mas, aunque la informacion proporcionada no lo confirma con datos de la variante ONNX.
- Opciones de despliegue: ONNX Runtime con el ejecutor de Ryzen AI / Vitis AI EP; Diffusers para el pipeline original; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / prompt | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SSD-1B_m1.0_npu (este) | ~1.300 M | Prompt CLIP (77 tokens) | Apache 2.0 | Gated en Hugging Face | Variante ONNX cuantizada para NPU Ryzen AI |
| SSD-1B (Segmind) | ~1.300 M | Prompt CLIP (77 tokens) | Apache 2.0 | Publico en Hugging Face | Modelo base destilado de SDXL, sin cuantizacion NPU |
| SDXL | ~2.600 M (UNet) | Prompt CLIP (77 tokens) | CreativeML OpenRAIL++-M | Publico | Mayor calidad y coste computacional |
| SD 1.5 | ~860 M (UNet) | Prompt CLIP (77 tokens) | CreativeML OpenRAIL-M | Publico | Menor resolucion nativa y menor calidad que SSD-1B |

No se dispone de datos de rendimiento comparativo para la variante NPU en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Idioma: solo se declara soporte de ingles; los prompts en castellano pueden degradar la calidad de la generacion.
- Sesgos conocidos: al derivar de SDXL, hereda sesgos de representacion y estilo de los datos de entrenamiento originales; no se detallan analisis de sesgo en la informacion disponible.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar artefactos, anatomias incorrectas o contenido incoherente con el prompt.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de la licencia del modelo base SDXL del que deriva.
- Caveats de produccion: la cuantizacion para NPU puede introducir perdida de calidad frente al modelo en precision completa; no se publican metricas que cuantifiquen esa perdida.
- Dependencia de hardware: el beneficio principal (ejecucion en NPU) requiere hardware Ryzen AI compatible y el runtime adecuado; en otros entornos el modelo ONNX puede no ofrecer ventajas.
- Documentacion escasa: no se especifican versiones de ONNX Runtime, esquema de cuantizacion ni requisitos exactos de memoria.
- Tamano del repositorio elevado (21,8 GB), lo que implica requisitos de almacenamiento y descarga considerables.

## Enlaces

- Hugging Face: https://huggingface.co/amd/SSD-1B_m1.0_npu
- Paper de referencia citado en los tags: https://arxiv.org/abs/2401.02677
- Modelo base SSD-1B (Segmind): https://huggingface.co/segmind/SSD-1B (enlace inferido del modelo base, no incluido en la informacion proporcionada)
