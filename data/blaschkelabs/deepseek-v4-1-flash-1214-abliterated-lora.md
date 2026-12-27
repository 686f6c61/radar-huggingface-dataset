# blaschkelabs/DeepSeek-V4.1-Flash-1214-Abliterated-LoRA

## Resumen

DeepSeek-V4.1-Flash-1214-Abliterated-LoRA es un adaptador LoRA PEFT de 6,6 MB que aplica una edicion de eliminacion de rechazos (abliteration) sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 (revision 1589ebaa). Lo publica blaschkelabs y es la misma intervencion que su modelo completo DeepSeek-V4.1-Flash-1214-Abliterated, pero empaquetada como LoRA para no tener que descargar los aproximadamente 510 GB de pesos modificados.

El modelo base es un transformer MoE (mixture of experts) de la familia DeepSeek V4.1 Flash, con 40 capas y pesos en FP8. El adaptador opera sobre los modulos de salida de atencion (attn.wo_b) y de salida del experto compartido (ffn.shared_experts.w2) en las 40 capas, dejando intactos los expertos enrutados.

Su relevancia practica radica en que permite activar y desactivar la edicion dentro de un mismo proceso de vLLM: las peticiones que usan el nombre del modelo editado reciben la version sin rechazos y las que usan el nombre del base permanecen sin editar. La licencia MIT y el formato estandar PEFT facilitan su integracion, aunque requiere un plugin especifico de vLLM y hay restricciones de configuracion (tensor parallelism de 2 o mas, sin sequence parallelism).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 2) sobre transformer MoE DeepSeek V4.1 Flash, 40 capas |
| Parametros totales | No disponible para el modelo base; el adaptador contiene 160 tensores float32 (6,6 MB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se distribuye en float32; el modelo base usa pesos FP8; existe version GGUF del adaptador para llama.cpp con un GGUF cuantizado del modelo base 1214 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | PEFT: adapter_config.json + adapter_model.safetensors (safetensors); tambien version GGUF del adaptador |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado desde cero, sino de una edicion de pesos con forma de LoRA. La transformacion aplicada es W' = W − 2.0 · B Bᵀ W, donde B (5120 x 2 por capa) es una base ortonormal de dos direcciones de rechazo. Como el cambio tiene rango 2, un LoRA de rango 2 lo representa exactamente: lora_B = B y lora_A = −2.0 · Bᵀ W, con W como el peso FP8 original desquantizado a float32. Se configura con r = 2 y lora_alpha = 2, de modo que el factor de escala del LoRA es 1.

El adaptador cubre las 40 capas del modelo en dos modulos: attn.wo_b (salida de atencion) y ffn.shared_experts.w2, mapeado en vLLM a ffn.shared_experts.down_proj (salida del experto compartido). Los expertos enrutados no se editan y no necesitan adaptador. El archivo contiene 160 tensores float32, con sha256 d94a12acd6948bc72d89489a8d8e905791de847d5ba1800d3fbdf63aaa2c5a05.

La diferencia tecnica respecto al repo principal es el redondeo FP8: el repo principal almacena los pesos editados en FP8, redondeando la edicion una vez, mientras que este adaptador suma la edicion a los pesos FP8 originales a precision completa durante la inferencia. El resultado es muy cercano pero no identico: la edicion cambia los pesos editados en torno al 4 % de su tamano, el redondeo FP8 supone aproximadamente la mitad de la edicion pero casi todo cae fuera de las dos direcciones de rechazo, y a lo largo de esas direcciones el repo principal y el adaptador difieren como maximo un 16 % de la edicion en cualquier tensor. No se especifican datos de entrenamiento, composicion del dataset ni uso de RLHF o DPO para el modelo base.

## Capacidades

- Eliminacion de rechazos (abliteration): modifica las direcciones de rechazo del modelo base para reducir negativas a peticiones, en las 40 capas.
- Conmutacion en caliente: con vLLM es posible atender peticiones con el modelo editado y con el base sin editar desde el mismo proceso.
- Generacion de texto y razonamiento heredados del modelo base DeepSeek-V4.1-Flash-1214 (capacidades concretas no detalladas en la informacion disponible).
- Soporte de inferencia con vLLM mediante plugin incluido (vLLM v0.31.0) y con llama.cpp a traves de la version GGUF del adaptador.
- Compatibilidad con el formato PEFT estandar, aunque solo vLLM y llama.cpp estan probados.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: permite medir el efecto de eliminar dos direcciones de rechazo sobre el comportamiento del modelo comparando, en el mismo motor, peticiones al adaptador y al base sin editar.
- Evaluacion controlada A/B: al poder activar y desactivar la edicion en un mismo proceso de vLLM, se pueden lanzar baterias de prompts identicas a ambos modelos y comparar respuestas sin cambios de infraestructura.
- Despliegue de un modelo sin rechazos con huella de almacenamiento minima: descarga de 6,6 MB de adaptador mas los pesos originales, frente a los cerca de 510 GB del repo completo editado, adecuado para entornos con espacio limitado.
- Servicios que necesitan ambos comportamientos: una misma instancia de vLLM puede atender investigacion con el modelo editado y produccion con el base, seleccionando el modelo por nombre en cada peticion.
- Pruebas de robustez y red teaming: el adaptador facilita generar respuestas del modelo sin filtros de rechazo para estudiar riesgos y limites antes de decidir politicas de despliegue.
- Experimentacion con llama.cpp en hardware con cuantizacion: la version GGUF del adaptador, probada sobre un GGUF cuantizado del 1214, permite aplicar la edicion en entornos de inferencia local con llama.cpp.
- Desarrollo de plugin y soporte LoRA para DeepSeek V4.1: el plugin incluido sirve como referencia para anadir soporte LoRA a la clase de modelo de vLLM, reutilizable en otros adaptadores sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que no volvio a ejecutar la evaluacion completa con el adaptador y remite al repo principal (DeepSeek-V4.1-Flash-1214-Abliterated) para los resultados, el metodo y las limitaciones. En la informacion facilitada solo se describen comprobaciones de pesos y de comportamiento comparando el adaptador con el repo principal, sin cifras de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- El adaptador por si solo ocupa 6,6 MB (160 tensores float32), pero la inferencia requiere cargar los pesos completos de deepseek-ai/DeepSeek-V4.1-Flash-1214, aproximadamente 510 GB en el repo editado equivalente; no se da la cifra exacta de VRAM para el base.
- Configuracion probada: vLLM v0.31.0 (imagen vllm/vllm-openai:v0.31.0) sobre 4 x B300 con tensor parallelism 4, usando la API Python de vLLM.
- Se exige tensor parallelism de 2 o mas y sin sequence parallelism; con TP 1 o con sequence parallelism, vLLM fusiona el experto compartido (y con SP tambien wo_b) en kernels que omiten el LoRA. El plugin desactiva la fusion del experto compartido con VLLM_DISABLE_DSV4_MEGAMOE_SHARED_EXPERT_FUSION=1.
- Con --enable-lora, vLLM ejecuta los expertos enrutados con el kernel Marlin en lugar de FlashInfer, aunque los expertos no estan editados; las salidas difieren ligeramente del repo principal y la velocidad puede cambiar, sin mediciones publicadas.
- Opciones de despliegue: vLLM con el plugin incluido (instalacion con pip install --no-deps ./dsv41-lora/vllm_plugin y servido con --enable-lora --max-lora-rank 8 --lora-target-modules wo_b down_proj --lora-modules abliterated=./dsv41-lora), o llama.cpp con la version GGUF del adaptador. Otros frameworks no han sido probados.
- Latencia y throughput: no disponibles (el autor indica que no midio la velocidad).
- No hay datos que indiquen que el modelo completo quepa en GPU de consumo; el adaptador es ligero pero no reduce el requisito de memoria de los pesos base.

## Comparativa con modelos similares

| Modelo | Formato y tamano de descarga | Contexto | Rendimiento | Licencia | Notas de disponibilidad |
|---|---|---|---|---|---|
| Este LoRA (DeepSeek-V4.1-Flash-1214-Abliterated-LoRA) | LoRA PEFT, 6,6 MB + pesos originales | No disponible | Sin reevaluacion completa; muy cercano al repo principal segun comprobaciones | MIT | HF; requiere plugin de vLLM; version GGUF disponible |
| DeepSeek-V4.1-Flash-1214-Abliterated (repo principal) | Pesos completos FP8 editados, ~510 GB | No disponible | Evaluacion publicada en su model card | No disponible en la informacion facilitada | HF; configuracion evaluada y mas rapida segun el autor; no permite conmutar la edicion |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | Pesos originales, revision 1589ebaa | No disponible | Base de referencia | No disponible en la informacion facilitada | HF; sirve sin el plugin ni el adaptador, sin la edicion |
| DeepSeek-V4.1-Flash-1214-Abliterated-LoRA-GGUF | Adaptador GGUF para llama.cpp | No disponible | Probado sobre un GGUF cuantizado del 1214; sin cifras | No disponible en la informacion facilitada | HF; orientado a llama.cpp |

No se dispone de datos sobre otros modelos de la misma categoria fuera de la familia DeepSeek-V4.1-Flash-1214.

## Limitaciones y advertencias

- La edicion elimina direcciones de rechazo, por lo que el modelo puede responder a peticiones que el base rechaza; el autor advierte de que las limitaciones estan descritas en la model card del repo principal.
- No es byte-exacto respecto al repo principal: la edicion se suma a precision completa sobre los pesos FP8 originales, con diferencias de hasta el 16 % de la edicion a lo largo de las direcciones de rechazo en algun tensor; el repo principal es la referencia exacta de la evaluacion.
- Con --enable-lora en vLLM, los expertos enrutados pasan del kernel FlashInfer al kernel Marlin, lo que puede alterar ligeramente las salidas y el rendimiento incluso aunque los expertos no se editen; la velocidad no se ha medido.
- Requiere el plugin de vLLM incluido para vLLM v0.31.0; sin el, vLLM rechaza --enable-lora para este modelo. Solo vLLM y llama.cpp han sido probados; otros frameworks son compatibles en formato PEFT pero sin verificar.
- La opcion --lora-target-modules wo_b down_proj es obligatoria; sin ella, vLLM envuelve tambien los expertos enrutados en su capa MoE LoRA y el modelo falla al arrancar.
- Restriccion de despliegue: tensor parallelism de 2 o mas y sin sequence parallelism; con TP 1 o SP se omiten silenciosamente las capas LoRA fusionadas.
- La model card del adaptador no documenta sesgos, tasas de alucinacion ni idiomas soportados; estos datos deben consultarse en la model card original del modelo base (no incluida en la informacion facilitada).
- La licencia MIT se aplica al adaptador; no se especifica en la informacion disponible la licencia o condiciones de uso comercial de los pesos base de deepseek-ai/DeepSeek-V4.1-Flash-1214, que conviene verificar antes de uso en produccion.
- El repositorio tiene 0,0 GB reportados en el indice de Hugging Face, pero el archivo del adaptador descrito en la model card ocupa 6,6 MB; conviene comprobar la integridad con el sha256 indicado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/blaschkelabs/DeepSeek-V4.1-Flash-1214-Abliterated-LoRA
- Modelo principal editado (pesos completos): https://huggingface.co/blaschkelabs/DeepSeek-V4.1-Flash-1214-Abliterated
- Version GGUF del adaptador para llama.cpp: https://huggingface.co/blaschkelabs/DeepSeek-V4.1-Flash-1214-Abliterated-LoRA-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214 (revision 1589ebaa)
- Model card original del modelo base, referenciado para opciones de servido: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
