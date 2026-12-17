# abbuibuibui/Yunyun-Lora

## Resumen

Yunyun-Lora es un conjunto de adaptadores LoRA de personaje para modelos de difusion SDXL, entrenados por el usuario abbuibuibui para representar a Yunyun, personaje de la serie KonoSuba. El repositorio no contiene un modelo generativo completo, sino pesos LoRA que se aplican sobre bases concretas: la linea principal usa waiIllustriousSDXL v17, y el mismo repositorio incluye dos lineajes adicionales en subcarpetas, uno para AutismMix Pony y otro para MOSS-Image. El proposito es fijar la identidad visual del personaje (cabello castano largo, ojos castanos o rojos segun el lineaje, mechones laterales y cinta roja) y varios conjuntos de ropa mediante tokens de activacion.

El entrenamiento se realizo sobre 60 imagenes fijas repartidas en cuatro carpetas de vestuario, con LoRA de dimension 32 y alpha 16 aplicado a UNet y text encoders, AdamW8bit, learning rate de 1e-4 en UNet y 5e-5 en text encoders, precision bf16 y buckets de 1024. Se publican siete epocas formales (E1-E7) para la linea WAI/Illustrious, con E6 como valor por defecto recomendado a fuerza 0.8.

Su relevancia es acotada: es un adaptador de personaje de nicho, con 310 descargas y sin likes en el momento de la consulta, orientado a generacion de imagenes anime con prompts especificos. No es un modelo de lenguaje ni un sistema multimodal de proposito general, y su uso esta sujeto a la licencia CreativeML OpenRAIL-M y a los derechos del personaje original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre SDXL / Illustrious; dimension 32, alpha 16, aplicado a UNet y text encoders |
| Parametros totales | No disponible (adaptador LoRA; el archivo E6 de AutismMix Pony pesa 456.582.692 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusion de imagenes) |
| Tipos de cuantizacion | No disponible; pesos en safetensors, entrenados en bf16 |
| Idiomas soportados | Ingles y chino (prompts y documentacion) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con alpha 16 insertado en las capas de atencion del UNet y de los text encoders de SDXL. La linea principal se entrena sobre waiIllustriousSDXL v17, un checkpoint de la familia Illustrious orientado a anime. Existen dos lineajes adicionales en subcarpetas: `autism_pony/`, entrenado sobre AutismMix Pony y renderizado con AutismMix Confetti, y `moss/`, para MOSS-Image. La model card advierte explicitamente de no mezclar bases, prompts ni negativos entre los tres lineajes.

El dataset consta de 60 imagenes fijas en cuatro carpetas de vestuario, con leyendas que comienzan por `yunyun_konosuba, <outfit>, ...`, `keep_tokens=2` y repeticiones 3. Se entrenaron 7 epocas; E6 y E7 provienen de una reanudacion desde `yunyun_rE6S1008`. La evaluacion se hizo con 10 escenas por peso (0.4, 0.6, 0.8 y 1.0) para E5, E6 y E7, concluyendo que E6 ofrece el mejor equilibrio a 0.8. Los tokens de activacion son `yunyun_konosuba` para identidad, `yunyun_konosuba_adventurer_outfit` (28 de 60 imagenes), `yunyun_konosuba_crimson_demon_school_outfit` (24 de 60) y tokens menores de gym y loungewear (5 y 3 imagenes).

## Capacidades

- Generacion de imagenes de personaje anime mediante difusion SDXL con el LoRA aplicado.
- Fijacion de identidad visual de Yunyun: cabello castano largo, ojos castanos (o rojos en el lineaje Pony), mechones laterales y cinta roja.
- Control de vestuario mediante tokens especificos: traje de aventurera, uniforme de la escuela de demonios carmesi, gym y ropa de estar por casa.
- Compatibilidad con prompts en ingles y chino.
- Soporte de pesos por fuerza de LoRA (0.4 a 1.0), con 0.8 recomendado en la linea WAI y 1.0 en la linea Pony.
- No soporta tool calling, agentes, razonamiento multi-paso, vision de entrada ni audio: es un adaptador de difusion de imagenes.

## Casos de uso

- Ilustracion de fan art de KonoSuba: aplicar el LoRA a 0.8 sobre waiIllustriousSDXL v17 con el token `yunyun_konosuba` para obtener retratos consistentes del personaje en distintos encuadres.
- Generacion de variantes de vestuario: combinar `yunyun_konosuba_adventurer_outfit` o `yunyun_konosuba_crimson_demon_school_outfit` para producir escenas con la indumentaria canonica, util en proyectos de fan comic o fichas de personaje.
- Creacion de material para comunidades de rol o fan fiction: generar retratos y escenas de fondo nocturno con CFG 4.5, 28 pasos y CLIP skip 2, ajustando la fuerza del LoRA para equilibrar fidelidad y estilo.
- Prototipado de personajes derivados: usar el LoRA como base para mezclas o para entrenar variantes con poses y expresiones adicionales, aprovechando los tokens de identidad ya establecidos.
- Comparacion de lineajes artisticos: renderizar el mismo prompt sobre WAI/Illustrious, AutismMix Pony y MOSS-Image para evaluar diferencias de estilo, siempre sin mezclar prompts ni negativos entre lineajes.
- Generacion de imagenes de referencia para datasets: producir un conjunto controlado de vistas (frontal, tres cuartos, perfil, cuerpo completo) que sirva como material de partida para anotacion o entrenamiento posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion es cualitativa: una comparativa horizontal de 10 escenas por peso (0.4, 0.6, 0.8 y 1.0) para E5, E6 y E7 en la linea WAI, con conclusion de que E6 a 0.8 ofrece el mejor equilibrio general y E7 queda cerca. No hay metricas numericas como FID, CLIP score ni similitud de identidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Al ser un LoRA sobre SDXL, la inferencia requiere cargar el checkpoint base SDXL completo (tipicamente 6-8 GB en fp16) mas el adaptador, que es de tamano reducido (el E6 de la linea Pony pesa unos 456 MB).
- GPU recomendadas: no disponible en la informacion proporcionada. Por la naturaleza de SDXL, se espera que funcione en GPUs con al menos 8-12 GB de VRAM, pero el autor no publica requisitos.
- Cabe en GPU consumer: no confirmado por el autor; no hay datos de pruebas en RTX 4090, 3090 u otras.
- Opciones de despliegue: la libreria declarada es diffusers; tambien puede usarse en interfaces compatibles con SDXL y LoRA (por ejemplo, Automatic1111 o ComfyUI), aunque no se mencionan explicitamente en la model card.
- Latencia y throughput: no disponibles. Los parametros de muestreo de ejemplo son Euler a, 28 pasos, CFG 4.5, CLIP skip 2, resolucion 832x1216 en la linea WAI, y Euler a, 24 pasos, CFG 6, CLIP skip 2 en la linea Pony.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Yunyun-Lora (este) | LoRA de personaje | waiIllustriousSDXL v17, AutismMix Pony, MOSS-Image | No disponible (LoRA dim 32) | No aplica | CreativeML OpenRAIL-M | Hugging Face y ModelScope |
| LoRA de personaje SDXL generico | LoRA de personaje | SDXL / Illustrious | No disponible | No aplica | Variable segun autor | Hugging Face, Civitai |
| Checkpoint SDXL base | Modelo completo | SDXL | No disponible en la informacion | No aplica | CreativeML OpenRAIL-M | Hugging Face |

No se dispone de datos comparativos de rendimiento ni de modelos alternativos concretos en la informacion proporcionada. La comparativa se limita a categoria y disponibilidad.

## Limitaciones y advertencias

- Es un derivado no oficial de un personaje con derechos de autor; los derechos de Yunyun pertenecen a sus titulares y la model card indica uso fan no comercial.
- La licencia CreativeML OpenRAIL-M impone restricciones de uso; conviene revisar sus clausulas antes de cualquier despliegue comercial.
- El repositorio contiene tres lineajes con bases distintas (WAI/Illustrious, AutismMix Pony y MOSS-Image); mezclar bases, prompts o negativos entre ellos produce resultados incorrectos.
- El token de traje de aventurera es el mas robusto; el uniforme de la escuela de demonios carmesi requiere el token alternativo y los conjuntos de gym y loungewear tienen muy pocas imagenes (5 y 3), por lo que su fidelidad sera menor.
- El lineaje Pony se valido con cabello castano y ojos rojos, distinto del lineaje WAI (ojos castanos); hay que ajustar el prompt segun la base.
- Riesgo de sobreajuste y de deriva de identidad fuera de las fuerzas recomendadas (0.8 en WAI, 1.0 en Pony).
- No hay datos de sesgos, alucinacion ni evaluacion cuantitativa; la evaluacion es puramente visual y subjetiva.
- El archivo `yunyun.safetensors` de la primera ronda no se publica; en la linea Pony, el archivo sin numero `yunyun.safetensors` corresponde a E7.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abbuibuibui/Yunyun-Lora
- Dataset en Hugging Face: https://huggingface.co/datasets/abbuibuibui/Yunyun-Dataset
- Modelo en ModelScope: https://www.modelscope.cn/models/abbuibuibui/Yunyun-Lora
- Dataset en ModelScope: https://www.modelscope.cn/datasets/abbuibuibui/Yunyun-Dataset
- Notas de evaluacion: `evaluation/横向测评记录.md` (dentro del repositorio)
- README en chino: `README_zh.md` (dentro del repositorio)
