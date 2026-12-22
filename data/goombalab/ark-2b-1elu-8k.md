# goombalab/ark-2b-1elu-8k

## Resumen

Ark 2B 1+ELU 8K es un checkpoint de la familia Ark, desarrollado por goombalab y asociado al artículo "Not Every Token Deserves Softmax" (arXiv:2612.06276). Se trata de un modelo de generacion de texto de 2.275B parametros entrenado con secuencias de 8.192 tokens, con 28 capas, 20 cabezas de consulta y 4 grupos de clave-valor (GQA), donde cada grupo KV mantiene un estado recurrente por capa.

Su relevancia radica en la arquitectura Ark, que sustituye el calculo clasico de atencion softmax por un mecanismo hibrido con estado recurrente, lo que reduce el coste de memoria y computo durante la decodificacion en contextos largos. El modelo se distribuye en safetensors en precision FP32 y se integra con Transformers mediante la libreria `fla`, que registra Ark en el ecosistema.

La informacion publica disponible es limitada: no consta licencia explicita, ni idiomas declarados, ni resultados de benchmarks, por lo que la evaluacion practica requiere pruebas propias antes de llevar el modelo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ark (transformer con atencion hibrida y estado recurrente por grupo KV; 28 capas, 20 cabezas de consulta, 4 grupos KV) |
| Parametros totales | 2,275 millones (2.275B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 8.192 tokens (longitud de entrenamiento) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en FP32; la carga verificada se realizo en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (FP32) |

## Arquitectura y entrenamiento

Ark es una arquitectura de transformer modificada en la que la atencion no se calcula con softmax sobre todos los tokens, sino que combina atencion con grupos KV (4 grupos, 20 cabezas de consulta, 28 capas) y un estado recurrente por grupo KV y por capa. Este diseno, descrito en el articulo "Not Every Token Deserves Softmax", pretende evitar el coste cuadratico de la atencion clasica en secuencias largas y habilitar decodificacion con cache recurrente.

El checkpoint se entreno con secuencias de 8.192 tokens. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La carga directa y la decodificacion con cache fueron verificadas en BF16 sobre una GPU H100, segun la model card.

## Capacidades

- Generacion de texto autoregresiva con ventana de 8.192 tokens.
- Decodificacion con cache recurrente (cached decoding), verificada en BF16 sobre H100.
- Integracion con la libreria Transformers mediante el registro de Ark en `fla`.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- El soporte multilingue no esta declarado en la informacion disponible.

## Casos de uso

- Procesamiento de documentos de hasta 8.192 tokens: el modelo puede resumir o extraer informacion de contratos, informes o articulos que caben en su ventana de contexto, con un coste de memoria inferior al de un transformer con atencion softmax completa.
- Generacion de texto en entornos con recursos limitados: con 2.275B parametros y estado recurrente, es candidato para despliegue en una unica GPU de gama media-alta, siempre que se valide la cuantizacion.
- Investigacion sobre arquitecturas hibridas: util como punto de partida para reproducir el articulo "Not Every Token Deserves Softmax" y comparar el comportamiento de atencion recurrente frente a softmax.
- Prototipado de asistentes conversacionales: su ventana de 8K permite mantener historiales de conversacion moderadamente largos en aplicaciones de demostracion.
- Generacion de codigo y texto tecnico: puede emplearse en tareas de autocompletado o redaccion tecnica, aunque sin benchmarks publicados conviene validar la calidad en el dominio concreto.
- Fine-tuning experimental: al estar en Transformers y safetensors, es facil adaptarlo con LoRA o QLoRA para tareas especificas de un dominio, una vez confirmada la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, 2.275B parametros en FP32 ocupan aproximadamente 9,1 GB (coincide con el tamano del repo); en BF16 serian unos 4,6 GB y en cuantizacion de 8 bits unos 2,3 GB, sin contar el estado recurrente ni el overhead de ejecucion.
- GPU recomendadas: la model card cita una H100 para la verificacion en BF16. No se especifican otras GPU.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 8-12 GB de VRAM en BF16 o cuantizado, aunque no hay confirmacion oficial.
- Opciones de despliegue: Transformers con la libreria `fla` (verificado). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la informacion proporcionada. Como referencia estructural, un transformer denso de ~2B parametros con contexto de 8K (por ejemplo, modelos de la familia Qwen2.5-1.5B o Llama 3.2 1B/3B) seria el comparador natural, pero no se aportan numeros para contrastar.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ark 2B 1+ELU 8K | 2,275B | 8.192 | no disponible | Atencion hibrida con estado recurrente |
| Alternativas densas ~2B | no disponible | no disponible | no disponible | No se aportan datos comparativos |

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Idiomas no declarados: se desconoce la cobertura multilingue real.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en MMLU, HumanEval, GSM8K ni tareas similares.
- Riesgo de alucinacion estandar en modelos de 2B sin datos de alineacion documentados.
- Requiere la libreria `fla` y un registro especifico en Transformers; no es un modelo plug-and-play en todos los stacks.
- El estado recurrente por grupo KV puede complicar la integracion con servidores de inferencia que asumen atencion softmax estandar.
- Ventana de contexto limitada a 8.192 tokens; no se documenta extension.
- El recuento de parametros no esta verificado oficialmente y no debe usarse para inferir VRAM sin medir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goombalab/ark-2b-1elu-8k
- Articulo: https://arxiv.org/abs/2612.06276
- Repositorio e instrucciones de instalacion: https://github.com/goombalab/ark#install
