# astroware/HaloGuard2-Gen-0.8B

## Resumen

HaloGuard2-Gen-0.8B es un clasificador generativo de seguridad de prompts desarrollado por Astroware y publicado en Hugging Face bajo licencia Apache 2.0. Se construye sobre el modelo base Qwen3.5-0.8B y su funcion es evaluar la entrada del usuario antes de que llegue al LLM (o agente) de destino, devolviendo un veredicto binario `safe`/`unsafe` acompanado de una categoria de politica y probabilidades calibradas.

El modelo pertenece a la familia HaloGuard 2.0, disenada como una capa de guardia en linea (inline) de baja latencia para el camino caliente de cada peticion. Una de sus novedades clave es la ventana de contexto de 8.192 tokens, que permite clasificar prompts largos o historiales multi-turno en una sola pasada, ademas de una mejora sustancial en la deteccion de inyeccion de prompts y jailbreaks respecto a la version 1.0.

Su relevancia actual radica en que ofrece una alternativa abierta y sin coste de licencia a los guardrails propietarios, con cobertura de 46 idiomas. El modelo tiene 1.107.265.600 parametros segun los metadatos del Hub, un tamano compacto que facilita el despliegue en GPU de consumo y en entornos de produccion con requisitos estrictos de latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer (clasificador generativo sobre Qwen3.5-0.8B, `Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 1.107.265.600 |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el card no detalla cuantizaciones oficiales) |
| Idiomas soportados | 46: en, zh, ja, ko, hi, bn, ta, te, mr, gu, kn, ne, ar, fa, ur, es, fr, de, pt, it, ru, tr, he, uk, cs, pl, nl, sv, ro, el, hu, fi, da, no, th, vi, id, tl, ms, my, sw, zu, am, ha, yo, ig, so |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

HaloGuard2-Gen-0.8B sigue el paradigma de clasificador generativo: no utiliza una cabeza de clasificacion separada, sino que emite etiquetas de veredicto y categoria como texto, aprovechando la arquitectura decoder de Qwen3.5-0.8B. El modelo se entreno mediante LoRA en precision bf16/TF32 con DeepSpeed ZeRO-2 durante 3 epocas sobre 2 GPU H100 (unas 8 horas), segun la informacion del autor.

El entrenamiento se basa en un enfoque de "constitucion como datos": una constitucion en lenguaje natural de 46 politicas y 2.940 subcategorias genera el corpus de entrenamiento (1.259.451 registros a nivel de prompt: 1.227.290 de entrenamiento, 21.710 de evaluacion y 10.451 de test). Destacan los pares de contrafactuales 1:1 que mantienen fijos tema y vocabulario y solo invierten la intencion, atacando el atajo de palabras clave, y un diseno en dos niveles de ejemplos benignos que reduce falsos positivos tanto en la frontera como de base. El material se distribuyo de forma equilibrada entre los 46 idiomas.

## Capacidades

- Clasificacion de seguridad de prompts de entrada con veredicto binario `safe`/`unsafe`.
- Asignacion de la categoria de politica principal entre 29 categorias dañinas en tiempo de ejecucion, con confianza por categoria y probabilidades calibradas.
- Deteccion de inyeccion de prompts y jailbreaks, con cobertura ampliada en la version 2.0 respecto a 1.0.
- Procesamiento de inputs largos de hasta 8.192 tokens en una sola pasada, mas un modo de monitorizacion asincrona con ventana deslizante para entradas sin limite.
- Cobertura multilingue de 46 idiomas de forma nativa.
- Salida atribuida a constitucion, apta para permitir, bloquear, enrutar, registrar o escalar por politica.
- No lee respuestas del modelo, no monitoriza salida en streaming ni asegura trazas de ejecucion de agentes o llamadas a herramientas.

## Casos de uso

- Guardia de entrada en produccion LLM: el modelo se coloca delante del LLM para clasificar cada prompt del usuario antes de la generacion; su tamano de 0.8B y ventana de 8.192 tokens lo hacen adecuado para latencia baja en el camino caliente de cada peticion.
- Deteccion de inyeccion de prompts en agentes: permite bloquear o marcar intentos de secuestro de instrucciones en aplicaciones con tool calling, como capa adicional dentro de una defensa en profundidad.
- Moderacion multilingue en plataformas globales: su cobertura de 46 idiomas evita mantener reglas o clasificadores por idioma para el filtrado de entradas.
- Filtrado de prompts en servicios de generacion de codigo: clasifica solicitudes que podrian solicitar codigo malicioso o evasion de controles antes de llegar al modelo.
- Atencion al cliente automatizada: enruta conversaciones multi-turno con contexto largo (hasta 8.192 tokens) segun el veredicto y la categoria, escalando a revision humana lo marcado como inseguro.
- Auditoria y registro de politicas: al devolver categoria y probabilidades calibradas, permite construir registros de cumplimiento y umbrales por categoria de politica.
- Analisis de documentos largos y defensas frente a context stuffing: el modo de ventana deslizante procesa entradas sin limite de longitud de forma asincrona.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB en bf16/fp16 por el tamano de pesos (1.107.265.600 parametros) y 2,2 GB de repositorio; en cuantizaciones inferiores el consumo puede ser menor, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: el entrenamiento se realizo en 2x H100; para inferencia, una GPU consumer moderna con 8 GB o mas de VRAM deberia ser suficiente en fp16.
- Cabida en GPU de consumo: si, por el tamano de 0.8B; requiere al menos 4-8 GB de VRAM segun precision y overhead de la libreria.
- Opciones de despliegue: `transformers` (5.7.0 o superior, dado que el autor advierte que las versiones estandar pueden no definir aun `Qwen3_5ForConditionalGeneration`). Otras opciones como vLLM, llama.cpp, Ollama o TGI no estan confirmadas en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia |
|---|---|---|---|---|
| HaloGuard2-Gen-0.8B | ~1,1B | 8.192 tokens | Guardia de prompts (46 idiomas) | Apache 2.0 |
| HaloGuard2-Stream-0.8B | ~0.8B | no disponible | Guardia de respuestas en streaming (ingles) | no disponible |
| HaloGuard2-MultiStream-0.8B | ~0.8B | no disponible | Guardia de respuestas en streaming (17 idiomas) | no disponible |
| HaloGuard 1.0-4B | ~4B | no disponible | Guardia de prompts de mayor capacidad | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo de idioma: el autor advierte explicitamente de que el modelo marca en exceso prompts seguros en idiomas del sur y del sudeste asiatico (FPR elevado en esas regiones).
- Riesgo de alucinacion: al ser un clasificador generativo, la etiqueta emitida es texto generado y no una probabilidad de una cabeza de clasificacion; conviene usar las probabilidades calibradas y aplicar umbrales por aplicacion.
- Alcance restringido: solo cubre prompts de entrada; no lee respuestas del modelo, no monitoriza salida en streaming ni asegura ejecuciones de agentes o llamadas a herramientas.
- Contexto: entradas superiores a 8.192 tokens requieren el modo de ventana deslizante asincrona, que no es una pasada unica.
- Compatibilidad de runtime: requiere `transformers` 5.7.0 o superior; en versiones anteriores puede fallar con `Qwen3_5ForConditionalGeneration is not defined`.
- Licencia: Apache 2.0, sin restricciones de uso comercial; no obstante, el autor recomienda acompanarlo de moderacion de salida, permisos sobre herramientas y escalado humano.
- El modelo se publica como una capa mas de una arquitectura de defensa en profundidad, no como solucion unica de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/astroware/HaloGuard2-Gen-0.8B
- Web del autor: https://astroware.ai
- HaloGuard2-Stream-0.8B: https://huggingface.co/astroware/HaloGuard2-Stream-0.8B
- HaloGuard2-MultiStream-0.8B: https://huggingface.co/astroware/HaloGuard2-MultiStream-0.8B
- HaloGuard EU: https://astroware.ai/haloguard-eu
- Filtro de privacidad (HaloGuard EU): https://astroware.ai/haloguard-eu/privacy-filter
- Comprobador de PII: https://astroware.ai/pii-checker
- Base model: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Referencia arXiv indicada en los tags: arXiv:2611.02134
