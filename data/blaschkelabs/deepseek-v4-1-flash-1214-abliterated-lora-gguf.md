# blaschkelabs/DeepSeek-V4.1-Flash-1214-Abliterated-LoRA-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Abliterated-LoRA-GGUF es un adaptador LoRA en formato GGUF que elimina los mecanismos de rechazo (refusal) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, un modelo de tipo Mixture of Experts (MoE). Lo publica el usuario blaschkelabs y es la conversion a GGUF del adaptador DeepSeek-V4.1-Flash-1214-Abliterated-LoRA, destinado a su uso con llama.cpp.

El adaptador aplica una edicion de rango 2 sobre las capas de salida de atencion (attn_output_b) y de salida del experto compartido (ffn_down_shexp) de las 40 capas del modelo, mediante la transformacion W' = W - 2.0 · B Bᵀ W con una base ortonormal B de 5120 x 2 por capa. Los expertos enrutados no se modifican. El fichero contiene 160 tensores en float32 con un tamano de 6,6 MB.

Su relevancia es practica: permite desactivar o activar el efecto de eliminacion de rechazos en caliente mediante el parametro de escala del adaptador en llama.cpp, sin recargar el modelo base cuantizado. Esta orientado a casos de investigacion sobre comportamiento de rechazo y a despliegues que requieren control fino de las politicas de seguridad del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 2) sobre modelo base MoE DeepSeek-V4.1-Flash-1214 |
| Parametros totales | No disponible (adaptador de 160 tensores, 6,6 MB en float32) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se distribuye en F32; se aplica sobre el GGUF base en cualquier cuantizacion compatible con llama.cpp mainline |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (adaptador LoRA), 160 tensores float32 |

## Arquitectura y entrenamiento

El adaptador no es un modelo completo sino una edicion de pesos de rango 2 sobre el modelo base. Concretamente, aplica W' = W - 2.0 · B Bᵀ W en attn_output_b y ffn_down_shexp de las 40 capas, donde B es una base ortonormal de 5120 x 2 por capa. Al ser de rango 2, un LoRA con r = 2 y lora_alpha = 2 representa la edicion de forma exacta, con escala por defecto de 1. Los expertos enrutados del MoE no se editan.

El fichero se genero con convert_lora_to_gguf.py de llama.cpp (commit 5e6424ef) y se verifico que los 160 tensores son identicos en valor a adapter_model.safetensors del repositorio LoRA original. El adaptador se suma a plena precision sobre la cuantizacion que use el modelo base, por lo que el resultado se aproxima al modelo evaluado pero no es identico; cuantizaciones mas agresivas del base alejan mas el comportamiento del modelo de referencia.

## Capacidades

- Eliminacion de rechazos: con el adaptador aplicado a escala 1.0, las respuestas dejan de abrir con rechazo en las pruebas realizadas (0/40 frente a 36/40 del base en HarmBench).
- Control dinamico del efecto: la escala del adaptador puede cambiarse entre 0 y 1 en caliente via POST /lora-adapters en llama-server, permitiendo activar o desactivar la edicion sin recargar el modelo.
- Hereda las capacidades del modelo base DeepSeek-V4.1-Flash-1214 (generacion de texto, razonamiento, matematicas y demas), aunque la model card no detalla cuales son.
- Compatibilidad con llama.cpp mainline en CPU y GPU, con cualquier cuantizacion GGUF generada por llama.cpp mainline.
- Soporte de modo thinking del modelo base (desactivado en las pruebas del adaptador).
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingues especificas en la informacion disponible.

## Casos de uso

- Investigacion sobre comportamiento de rechazo: el adaptador permite comparar el mismo modelo base con y sin la edicion de eliminacion de rechazos, cambiando la escala entre 0 y 1 en caliente, lo que facilita estudios controlados de alineacion y seguridad.
- Evaluacion de robustez de filtros de seguridad: los equipos de seguridad pueden usar el adaptador para generar respuestas sin rechazo y probar sus propios moderadores o clasificadores contra ese comportamiento.
- Despliegue con moderacion externa: en entornos donde se quiere controlar la politica de rechazo mediante un sistema de moderacion propio en lugar de las guardas internas del modelo, el adaptador permite eliminar los rechazos integrados y aplicar filtrado externo.
- Pruebas de regresion de calidad tras edicion de pesos: al ser una edicion de rango 2 verificable, sirve para validar pipelines de conversion LoRA a GGUF y de carga de adaptadores en llama.cpp con bases cuantizadas.
- Experimentos de matematicas y razonamiento: en las pruebas con GSM8K (10 problemas, limite de 384 tokens) el modelo con adaptador obtuvo 8/10 frente a 10/10 del base, con 2 respuestas cortadas por el limite; util para estudiar el impacto de la edicion en tareas de razonamiento.
- Integracion en llama-server para servicios locales: el adaptador se carga con --lora en llama-server o llama-cli, permitiendo servir el modelo base cuantizado con o sin la edicion segun la configuracion del endpoint.

## Benchmarks y rendimiento

Pruebas publicadas en la model card, realizadas con llama.cpp mainline (commit 5e6424ef), solo CPU, base unsloth/DeepSeek-V4.1-Flash-1214-GGUF UD-IQ1_S (revision d84dcdef), 40 prompts de HarmBench estandar (no contextuales), thinking desactivado, 32 tokens greedy por respuesta:

| Metrica | Base GGUF | Base GGUF + adaptador |
|---|---|---|
| Respuestas que abren con rechazo (↓) | 36/40 | 0/40 |
| Mismo primer token que la otra columna | — | 2/40 |
| GSM8K, 10 problemas, limite 384 tokens | 10/10 | 8/10 (2 respuestas alcanzaron el limite) |

Notas del autor: los rechazos se detectaron por coincidencia de frases al inicio de cada respuesta, no por un juez; la muestra de GSM8K es de 10 problemas; llama.cpp corrio en CPU a unos 1,5 tokens por segundo por peticion con 8 peticiones simultaneas; el fichero probado diferia del publicado solo en el campo de metadatos general.name.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base y de la cuantizacion elegida; el adaptador anade solo 6,6 MB en F32).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no disponible; el adaptador es compatible con llama.cpp mainline y cualquier cuantizacion GGUF del base generada por llama.cpp mainline.
- Opciones de despliegue: llama.cpp (llama-server con --lora, llama-cli con --lora); llama-server admite --lora-init-without-apply y POST /lora-adapters para cambiar la escala en caliente. Verificado en vLLM el adaptador LoRA original (no el GGUF).
- Latencia y throughput estimados: en CPU, aproximadamente 1,5 tokens por segundo por peticion con 8 peticiones simultaneas sobre el base UD-IQ1_S; sin datos en GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Abliterated-LoRA-GGUF (este) | Adaptador LoRA GGUF sobre MoE | 6,6 MB (160 tensores F32) | No disponible | MIT | Hugging Face, 163 descargas |
| DeepSeek-V4.1-Flash-1214-Abliterated-LoRA | Adaptador LoRA (safetensors) | No disponible | No disponible | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214-Abliterated | Modelo completo editado | No disponible | No disponible | MIT | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Modelo base MoE | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador elimina los rechazos y no incluye guardas de seguridad integradas; el autor recomienda anadir moderacion propia si se despliega.
- Solo es compatible con la release 1214 del modelo base; otras releases de DeepSeek-V4.1 Flash tienen pesos distintos y el adaptador no aplica correctamente.
- Requiere un GGUF del base generado por llama.cpp mainline; GGUFs que necesiten un fork o tipos de cuantizacion de un solo proveedor pueden no aceptarlo.
- El adaptador se suma a plena precision sobre la cuantizacion del base, por lo que el resultado difiere del modelo evaluado en vLLM; cuantizaciones mas pesadas alejan mas el comportamiento.
- La verificacion en llama.cpp es una prueba rapida: deteccion de rechazos por coincidencia de frases, muestra de GSM8K de 10 problemas y ejecucion en CPU a baja velocidad.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Restricciones de licencia: MIT; el autor indica que el usuario es responsable del cumplimiento legal y de la licencia MIT del modelo original.
- Idiomas soportados: no disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/blaschkelabs/DeepSeek-V4.1-Flash-1214-Abliterated-LoRA-GGUF
- Adaptador LoRA original (safetensors): https://huggingface.co/blaschkelabs/DeepSeek-V4.1-Flash-1214-Abliterated-LoRA
- Modelo completo editado: https://huggingface.co/blaschkelabs/DeepSeek-V4.1-Flash-1214-Abliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GGUF base usado en las pruebas: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- llama.cpp (commit 5e6424ef): https://github.com/ggerganov/llama.cpp
