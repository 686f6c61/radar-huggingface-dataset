# hanbatu/crm-destek-qwen25-3b-lora

## Resumen

`hanbatu/crm-destek-qwen25-3b-lora` es un adaptador LoRA (PEFT) publicado por el usuario hanbatu sobre el modelo base `Qwen/Qwen2.5-3B-Instruct`, orientado a generacion de texto conversacional en el ambito de CRM y soporte (el nombre del repositorio sugiere "CRM destek", es decir, soporte de CRM en turco). El repositorio contiene unicamente los pesos del adaptador (0,1 GB), no el modelo completo, por lo que su uso requiere cargar el modelo base Qwen2.5-3B-Instruct y aplicar el adaptador con la libreria `peft`.

El modelo es relevante como ejemplo de ajuste fino ligero de un LLM de 3.000 millones de parametros para una tarea vertical concreta, con un coste de almacenamiento minimo y compatible con el ecosistema `transformers`. No obstante, la model card esta practicamente vacia (plantilla sin rellenar), no se declara licencia ni idiomas, y no hay informacion publicada sobre datos de entrenamiento, hiperparametros ni evaluacion. Cualquier uso en produccion deberia partir de una validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (base: Qwen2.5-3B-Instruct) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 3.000 millones (3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion del adaptador; el modelo base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens segun documentacion de Qwen (no confirmado en esta ficha) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible (el nombre del repo sugiere turco, sin confirmar) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA (Low-Rank Adaptation) que se aplica sobre `Qwen/Qwen2.5-3B-Instruct`, un transformer decoder-only de 3.000 millones de parametros. La libreria declarada es `peft` (version 0.22.0 segun la seccion de framework versions de la model card) y el pipeline es `text-generation`. El tamano del repositorio (0,1 GB) es coherente con un adaptador de rango bajo y no con un checkpoint completo.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos, el rango y alpha del LoRA, la tasa de aprendizaje, el regimen de precision (fp16/bf16) ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card conserva la plantilla por defecto con marcadores "[More Information Needed]" en todas las secciones, incluida la de detalles de entrenamiento. Tampoco se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en el dominio de CRM y soporte, segun la denominacion del repositorio.
- Hereda las capacidades del modelo base Qwen2.5-3B-Instruct (razonamiento basico, generacion de codigo, matematicas elementales, soporte multilingue del base), aunque el ajuste LoRA puede haber desplazado el comportamiento hacia el dominio especifico.
- Soporte de tool calling / function calling: no confirmado para el adaptador; el modelo base Qwen2.5-Instruct lo soporta, pero no hay evidencia de que el ajuste lo preserve.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el nombre del repositorio sugiere turco, pero no se declara.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Atencion al cliente automatizada: el adaptador puede desplegarse sobre Qwen2.5-3B-Instruct para gestionar conversaciones multi-turno de soporte, aprovechando la ventana de contexto del modelo base (hasta 32.768 tokens segun Qwen) para mantener el historial de la incidencia.
- Clasificacion y enrutado de tickets: ajustar el adaptador para etiquetar incidencias por categoria, prioridad o departamento dentro de un flujo de CRM, con la ventaja de que el coste de almacenamiento del adaptador es de 0,1 GB.
- Generacion de respuestas sugeridas para agentes humanos: el modelo puede redactar borradores de respuesta a partir del contexto del cliente y del historial de la cuenta, que el agente revisa antes de enviar.
- Resumen de conversaciones e historiales: sintetizar hilos largos de soporte en un resumen estructurado (motivo, acciones tomadas, estado) para registrar en el CRM.
- Extraccion de entidades de conversaciones: identificar nombres, numeros de pedido, fechas o productos mencionados en el dialogo para poblar campos estructurados del CRM.
- Despliegue ligero en entornos con recursos limitados: al ser un adaptador sobre un modelo de 3B, puede servirse en una unica GPU consumer o incluso en CPU con cuantizacion del base, lo que facilita prototipos y entornos de staging.
- Experimentacion academica o interna con fine-tuning eficiente: sirve como referencia de como aplicar LoRA a Qwen2.5-3B-Instruct para una tarea vertical sin reentrenar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion cumplimentada ni metricas de ningun tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base. Como referencia orientativa del base Qwen2.5-3B-Instruct (no confirmado en la informacion proporcionada): en bf16/fp16 se requieren aproximadamente 6-7 GB de VRAM; en cuantizacion de 8 bits, unos 3,5-4 GB; en 4 bits, unos 2-2,5 GB. El adaptador LoRA anade un sobrecoste minimo (0,1 GB en disco).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el base en fp16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090, A10, L4, A100, H100). En consumer GPU de 8-12 GB es viable en fp16 o con cuantizacion; en GPUs de 24 GB o mas (RTX 4090, A100 40/80 GB) cabe con holgura y permite mayor longitud de contexto.
- Cabe en consumer GPU: si, en tarjetas de 8 GB o superiores con el base en fp16 o cuantizado; en 4-6 GB solo con cuantizacion agresiva del base.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador sobre el base), vLLM con soporte de adaptadores LoRA, TGI, y llama.cpp/Ollama si se fusiona el adaptador con el base y se convierte a GGUF. La fusion del adaptador en el modelo base es el paso previo recomendado para servir con motores que no gestionan adaptadores dinamicos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hanbatu/crm-destek-qwen25-3b-lora` | Adaptador sobre 3B | No disponible (base: hasta 32.768 tokens segun Qwen) | No disponible | No disponible | Hugging Face, 0 descargas, 0 likes |
| `Qwen/Qwen2.5-3B-Instruct` (base) | 3B | Hasta 32.768 tokens (segun documentacion de Qwen) | Benchmarks publicados por Qwen en su model card | Apache 2.0 (segun Qwen) | Hugging Face, ampliamente usado |
| `meta-llama/Llama-3.2-3B-Instruct` | 3B | 128.000 tokens | Benchmarks publicados por Meta | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| `microsoft/Phi-3.5-mini-instruct` | 3,8B | 128.000 tokens | Benchmarks publicados por Microsoft | MIT | Hugging Face, ampliamente usado |

Los datos de los modelos comparables provienen de sus respectivas model cards publicas y no se han verificado en esta ficha; se incluyen como referencia orientativa. El adaptador de hanbatu no tiene metricas propias publicadas, por lo que no es posible comparar su rendimiento en la tarea de CRM con estas alternativas.

## Limitaciones y advertencias

- La model card esta sin rellenar: no hay informacion sobre datos de entrenamiento, hiperparametros, evaluacion ni uso previsto, lo que impide verificar la calidad y el comportamiento real del adaptador.
- Licencia no declarada: no se especifica bajo que terminos se distribuye el adaptador. El modelo base Qwen2.5-3B-Instruct se publica bajo Apache 2.0 segun Qwen, pero la ausencia de licencia explicita en el adaptador es un riesgo legal para uso comercial.
- Idiomas no declarados: el nombre del repositorio sugiere turco, pero no hay confirmacion; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: inherente a los modelos de 3B, especialmente en tareas de soporte donde se generan datos concretos (numeros de pedido, fechas, politicas). No hay evaluacion que cuantifique este riesgo.
- Sesgos conocidos: no disponibles; no se ha documentado ninguna evaluacion de sesgo.
- Restricciones de contexto: el adaptador no modifica la ventana de contexto del base, pero no se confirma en la informacion proporcionada cual es la longitud efectiva soportada tras el ajuste.
- Caveat de produccion: con 0 descargas y 0 likes, el repositorio no muestra validacion por parte de la comunidad. Se recomienda auditar el adaptador y evaluarlo con un conjunto propio antes de cualquier despliegue.
- Dependencia del modelo base: el adaptador no es autonomo; requiere descargar y cargar Qwen2.5-3B-Instruct, lo que anade requisitos de hardware y de licencia del base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hanbatu/crm-destek-qwen25-3b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Paper de LoRA (referenciado en los tags del repositorio): https://arxiv.org/abs/1910.09700
- Libreria PEFT: https://huggingface.co/docs/peft
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
