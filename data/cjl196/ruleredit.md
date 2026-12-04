# cjl196/RulerEdit

## Resumen

RulerEdit es un adaptador LoRA de rango 16 para el modelo de edicion de imagen Qwen-Image-Edit-2511, desarrollado por Jinglin Chen, Shiyi Zhang, Zetong Zhao, Shilin Ma y Yansong Tang. Su proposito es la edicion cuantitativa de imagenes: modificar un objeto o parte de un objeto segun una longitud 3D especifica, en lugar de una instruccion difusa en lenguaje natural. La peticion de edicion se mide primero como una regla objetivo en 3D, cuya longitud se expresa como proporcion respecto a una regla de referencia en la misma imagen.

La innovacion central es la traduccion de esa medida a dos senales visuales con conciencia de profundidad: una escena desplazada que describe el movimiento y una superficie barrida que describe la forma final. Estas senales se inyectan como imagenes de condicion junto a la imagen fuente, de modo que el modelo de difusion recibe una guia geometrica explicita en lugar de tener que inferir la escala.

El adaptador es ligero (0,1 GB en el repositorio) y se publica bajo licencia MIT, lo que facilita su integracion sobre el modelo base. Es relevante para tareas de diseno, ingenieria y edicion asistida donde la magnitud del cambio importa tanto como su direccion, un escenario que los editores de imagen por prompt no cubren con precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre MM-DiT de Qwen-Image-Edit-2511 |
| Parametros totales | no disponible (adaptador; el modelo base se distribuye aparte) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`pytorch_lora_weights.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se inserta en las proyecciones query, key, value y output de ambos flujos de atencion en cada capa MM-DiT del modelo base, que permanece congelado. El rango es 16 con factor de escala 16. El entrenamiento usa flow matching sobre 10.156 pares de imagenes antes/despues renderizadas en Blender. Solo se anade ruido a la imagen que se va a generar, y la perdida normaliza por separado la region editada (el bounding box de la mascara objetivo expandido 10 pixeles) y el fondo.

El entrenamiento consta de 6.000 pasos con tamano de lote efectivo 48, unas 91 horas en seis GPU NVIDIA L20. Se usa AdamW con betas (0,9, 0,999), weight decay 1e-4 y clipping de gradiente en 1. La tasa de aprendizaje calienta durante 100 pasos hasta 5e-5, se mantiene constante hasta el paso 4.000 y decae por coseno hasta 5e-6 en el paso 6.000. La entrada admite hasta tres imagenes de condicion a 768x512: la fuente con un punto localizador azul, la escena desplazada y la superficie barrida coloreada por profundidad con la regla objetivo dibujada como flecha amarilla de doble punta. El muestreo emplea 40 pasos Euler de flow matching, classifier-free guidance 4, prompt negativo vacio y el reescalado de norma de Qwen.

## Capacidades

- Edicion de imagen guiada por longitud 3D cuantificada, no por prompt ambiguo.
- Traslacion de objeto completo mediante la escena desplazada.
- Redimensionado de objeto completo mediante la superficie barrida.
- Ediciones que exceden el objeto completo combinando ambas senales.
- Aceptacion de hasta tres imagenes de condicion con roles fijos por indice (imagen generada 0, fuente 1, escena desplazada 2, superficie barrida 3).
- Tolerancia a senales ausentes: si falta una cue, simplemente se omite manteniendo los indices.
- Integracion con un workbench que construye la regla a partir de cinco puntos elegidos por usuario o agente.
- No se documentan capacidades de tool calling, agentes, vision general, audio ni modo thinking.

## Casos de uso

- Diseno de producto: ajustar la longitud de un componente (por ejemplo, el asa de un utensilio) a una medida concreta expresada como proporcion respecto a una referencia en la misma foto, usando la superficie barrida para fijar la forma final.
- Ingenieria y prototipado: trasladar un modulo dentro de un ensamblaje una distancia 3D determinada, valiendose de la escena desplazada para describir el movimiento.
- Visualizacion de obra civil: modificar la altura de un elemento arquitectonico respecto a una referencia conocida en la imagen, con la regla objetivo como guia geometrica.
- Edicion asistida por agente: un agente selecciona cinco puntos, el workbench construye la regla y renderiza las cues, y el adaptador ejecuta la edicion de forma reproducible.
- Postproduccion y retoque tecnico: corregir dimensiones de objetos en fotografias de catalogo manteniendo coherencia de profundidad gracias a las cues coloreadas por profundidad.
- Docencia y demostraciones de geometria: generar pares antes/despues con cambios de longitud medibles para ilustrar conceptos de escala y proporcion en 3D.
- Investigacion en edicion cuantitativa: servir como baseline reproducible sobre Qwen-Image-Edit-2511 para experimentos de control geometrico en difusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen-Image-Edit-2511 y de su cuantizacion, no del adaptador (0,1 GB).
- GPU recomendadas: el entrenamiento se realizo en seis NVIDIA L20; para inferencia se requiere capacidad suficiente para el modelo base, dato no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio de codigo proporciona un workbench que carga el adaptador y ejecuta el muestreo; se configura con la variable `RULER_LORA_MODEL=cjl196/RulerEdit` o apuntando a una copia local. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el muestreo usa 40 pasos Euler con CFG 4.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|---|
| RulerEdit | LoRA sobre Qwen-Image-Edit-2511 | adaptador rango 16 | no disponible | Edicion cuantitativa por regla 3D | MIT |
| Qwen-Image-Edit-2511 | Modelo base de edicion de imagen | no disponible | no disponible | Edicion por prompt | no disponible |
| Alternativas de edicion por prompt | no disponible | no disponible | no disponible | Edicion en lenguaje natural | no disponible |

No se dispone de datos de rendimiento comparativo entre RulerEdit y otras alternativas de edicion cuantitativa en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no funciona de forma autonoma: requiere descargar por separado el modelo base Qwen/Qwen-Image-Edit-2511.
- Depende de un workbench externo para construir la regla a partir de cinco puntos y renderizar las cues; sin ese pipeline la edicion no es viable.
- El texto de entrada debe ser un prefijo fijo que explica el punto y las cues, seguido de una instruccion sin numeros; no acepta medidas numericas en el prompt.
- La calidad depende de la correcta seleccion de los cinco puntos y del renderizado de las senales de profundidad.
- Entrenado exclusivamente con pares renderizados en Blender (10.156 pares), lo que puede limitar la generalizacion a fotografias reales con ruido, oclusiones o iluminacion compleja.
- No se documentan sesgos, idiomas soportados ni comportamiento multilingue.
- Riesgo de alucinacion geometrica: el modelo puede generar formas plausibles pero dimensionalmente incorrectas si las cues son ambiguas.
- La licencia MIT del adaptador no exime de verificar la licencia y condiciones del modelo base para uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario no verificados.

## Enlaces

- Hugging Face: https://huggingface.co/cjl196/RulerEdit
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Paper: https://arxiv.org/abs/2612.06292
- Project page: https://cjl196.github.io/RulerEdit-page/
- Codigo: https://github.com/CJL196/RulerEdit
- Contrato de prompt: https://github.com/CJL196/RulerEdit/blob/main/workbench/prompt_contract.py
