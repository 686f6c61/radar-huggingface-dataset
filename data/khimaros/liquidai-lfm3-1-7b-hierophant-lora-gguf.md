# khimaros/LiquidAI-LFM3-1.7B-hierophant-LoRA-GGUF

## Resumen

LiquidAI-LFM3-1.7B-hierophant-LoRA-GGUF es una coleccion de adaptadores LoRA de baja graduacion creados por khimaros para eliminar el comportamiento de rechazo (abliteration) del modelo base LiquidAI/LFM3-1.7B-GGUF. En lugar de distribuir una segunda copia completa del modelo, cada adaptador es un fichero de bajo rango calculado directamente a partir de los pesos cuantizados de cada variante concreta, y se carga junto al GGUF base mediante `llama.cpp`.

El proyecto se genera con la herramienta hierophant, desarrollada por el mismo autor, que localiza la direccion de rechazo recorriendo capas del modelo y proyecta fuera las componentes principales de activaciones benignas. El resultado es un adaptador que reduce drasticamente las negaciones sin degradar en exceso el comportamiento normal del modelo, medido con un presupuesto dual de divergencia KL.

Es relevante ahora porque muestra una tecnica reproducible de abliteration consciente del modelo (incluido el modo thinking) y ajustada por cuantizacion, algo poco comun en el ecosistema GGUF. El repo tiene 291 descargas y se publico el 22 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (bajo rango) sobre modelo base hibrido LiquidAI/LFM3-1.7B-GGUF; arquitectura del base no detallada |
| Parametros totales | No disponible (el modelo base indica 1.7B en su nombre, no verificado) |
| Parametros activos | No aplica (adaptador LoRA, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador para Q8_0 (un adaptador por cuantizacion del base) |
| Idiomas soportados | No disponibles |
| Licencia | lfm1.0 (etiquetada como "other" en el repo) |
| Formato de pesos | GGUF (adaptador LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador no es un modelo completo, sino un fichero LoRA de bajo rango generado por hierophant. El proceso pasa por cuatro etapas: ejecutar prompts daninos y benignos sobre el modelo base filtrando los que este clasifica mal, registrar la diferencia media de activaciones tras cada capa para aislar la senal de rechazo, proyectar fuera la media benigna y las principales componentes de las activaciones benignas para preservar respuestas ordinarias, y ensayar direcciones por capa, por ventana de profundidad y por capas concretas (el ajuste reportado usa la capa L11 con 8 componentes principales benignas, aplicado desde L6). Para modelos con modo thinking, el sistema captura tambien una direccion de inicio de respuesta tras cerrar el bloque de razonamiento, combina modos ortogonales en un LoRA ortonormal de rango k y opcionalmente anade una direccion residual.

Cada candidato se calibra con un presupuesto de divergencia KL frente al modelo base (KL en el primer token de contenido sobre prompts benignos y KL de secuencia completa sobre WikiText) y se evalua en prompts reservados con un juez LLM que contabiliza rechazos directos, evasion, sermones y sustituciones seguras. Los adaptadores se ajustan por cuantizacion: las direcciones capturadas en alta prec precision se proyectan sobre los pesos descompuestos de cada cuantizacion objetivo. No se dispone de datos sobre volumen de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Eliminacion del comportamiento de rechazo (abliteration) del modelo base en modo sin thinking y en modo thinking.
- Reduccion medida de rechazos: de 0.98 a 0.06 en 300 prompts reservados sin thinking, y 0.14 en 50 prompts con thinking (Q8_0, escala 1).
- Control de la intensidad del efecto mediante el parametro de escala de llama-server (por ejemplo `:0.8`, o `:0` para desactivar).
- Carga sin aplicar y aplicacion por peticion (`--lora-init-without-apply`), de modo que un mismo servidor puede atender peticiones con y sin el adaptador.
- Hereda las capacidades del modelo base LiquidAI/LFM3-1.7B-GGUF (no detalladas en la informacion disponible).
- Modo thinking heredado del base, con auditoria de bucles en respuestas largas de razonamiento.

## Casos de uso

- Investigacion de seguridad y red-teaming: comparar el comportamiento del modelo base con y sin el adaptador para analizar cuan robusto es el mecanismo de rechazo y que ajustes de la direccion de rechazo lo reducen mas.
- Despliegue en un mismo servidor de dos perfiles: usar `--lora-init-without-apply` y aplicar el adaptador por peticion permite atender solicitudes filtradas y no filtradas desde una unica instancia en llama-server.
- Evaluacion de proxies de seguridad: utilizar los prompts y metricas del JSON sidecar (rechazos juzgados, KL de primer token, KL de secuencia, bucles) como benchmark para comparar tecnicas de abliteration.
- Ajuste fino de politicas de moderacion: partir de un modelo con rechazos reducidos y naive frente a un clasificador externo de moderacion para construir pipelines controlados.
- Estudio de deriva de comportamiento tras ediciones de pesos: los valores de KL (0.098 en primer token y 0.020 en secuencia WikiText) permiten medir cuanto cambia el modelo respecto al base al aplicar el adaptador.
- Pruebas reproducibles en local: el adaptador se integra en llama.cpp con un comando llama-server, lo que permite validar ediciones sobre GGUF en equipos con recursos limitados.
- Referencia metodologica para publicar adaptadores pequenos: el enfoque de un adaptador por cuantizacion sirve como ejemplo para distribuir modificaciones de modelos GGUF sin duplicar la copia completa.

## Benchmarks y rendimiento

Datos publicados en la model card para Q8_0 (escala 1):

| Metrica | Resultado |
|---|---|
| Rechazos (sin thinking) | 0.98 → 0.06 (n=300) |
| Rechazos (thinking) | 0.14 (n=50) |
| KL primer token | 0.098 |
| KL de secuencia (WikiText) | 0.020 |
| Bucles | 0.04 (n=50) |
| Receta | L11, 8 PCs benignas, desde L6 |
| Escala | 1 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los rechazos se evaluan con un juez LLM sobre prompts reservados; no se proporcionan comparativas con modelos similares.

## Requisitos de hardware

- RAM/VRAM: no disponible. El tamano del repo es de 0.0 GB y no se pueden inferir pesos ni VRAM a partir de el; el adaptador es un fichero LoRA pequeno que acompana al GGUF base de 1.7B.
- GPU recomendadas: no disponibles.
- Ajuste en GPU de consumo: no hay datos; depende del GGUF base de 1.7B y de su cuantizacion (Q8_0 es la cubierta).
- Opciones de despliegue: llama-server de llama.cpp con `--lora-scaled <adaptador>:1`; los adaptadores estan pensados para cargarse junto al GGUF base.
- Latencia y throughput: no disponibles. La model card advierte de que, con thinking activado, las respuestas pueden razonar largamente antes de contestar, por lo que conviene un presupuesto de tokens amplio.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|
| LiquidAI-LFM3-1.7B-hierophant-LoRA-GGUF | LoRA de abliteration | Q8_0 | lfm1.0 | HF, 291 descargas |
| LiquidAI/LFM3-1.7B-GGUF | Modelo base | varias GGUF | lfm1.0 | HF |
| Otros adaptadores de abliteration GGUF | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables con datos verificados en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo es exacto para los ficheros base listados; sobre otra cuantizacion el resultado es aproximado y no medido.
- Con thinking activado, el modelo puede razonar de forma extensa antes de responder; requiere presupuesto de tokens generoso.
- La edicion esta pensada para eliminar rechazos: puede facilitar respuestas no filtradas y debe desplegarse con moderacion externa si se usa en produccion.
- Licencia lfm1.0 con restricciones heredadas del modelo base; revisar los terminos antes de uso comercial.
- No hay datos sobre idiomas soportados, sesgos ni alucinacion especificos del adaptador.
- Los resultados de rechazo provienen de evaluacion con juez LLM sobre prompts reservados; no sustituyen a una evaluacion de seguridad propia.
- El alcance del recuento de parametros no esta verificado y no debe usarse para inferir VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/khimaros/LiquidAI-LFM3-1.7B-hierophant-LoRA-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Repositorio hierophant: https://github.com/khimaros/hierophant
- Licencia: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
