# Koshkasa/RPBizkit-Gemma4-v2-26B-A4B-basalt

## Resumen

RPBizkit-Gemma4-v2-26B-A4B-basalt es un paquete de pesos en formato Basalt para el modelo RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B, un merge de tipo MoE (26B totales, 4B activos) construido sobre la familia Gemma 4 de Google. Lo publica el usuario Koshkasa en Hugging Face y su unica aportacion es el empaquetado de los pesos para inferencia con Basalt, no el merge ni los finetunes subyacentes. El modelo base hereda la arquitectura de Google Gemma 4 26B-A4B-it, con decodificacion especulativa mediante el drafter oficial de Google (gemma-4-26B-A4B-it-assistant) incluido en el paquete.

El interes practico del artefacto es que demuestra un flujo de despliegue alternativo: el formato .basalt permite cargar el modelo con el runtime Basalt (jesdga95/basalt) y aprovechar el drafter para decodificacion especulativa, con velocidades reportadas de 80-118 tokens/s en generacion en una RTX 5060 Ti de 16 GB y 2500-4500 tokens/s en prefill. No es un modelo nuevo en cuanto a capacidad, sino un empaquetado que facilita la inferencia local con aceleracion.

La relevancia es limitada y muy especifica: cero descargas y cero likes en el momento de la consulta, licencia no declarada de forma explicita (derivada de los modelos base), etiqueta not-for-all-audiences y dependencia de un runtime no estandar que no es compatible con llama.cpp ni sus derivados. Es un artefacto para usuarios que ya trabajan con Basalt y quieren probar variantes de merge de Gemma 4 MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Google Gemma 4 26B-A4B-it) |
| Parametros totales | 26B (segun nombre del modelo y modelo base) |
| Parametros activos | 4B (segun nombre del modelo y modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el paquete ocupa 18,4 GB; el autor reporta 10,7 GiB en GPU y 5,3 GiB en RAM en su prueba) |
| Idiomas soportados | no disponible |
| Licencia | no disponible de forma explicita; el autor deriva apache-2.0 de los modelos base (Naphula/Goetia-26B-A4B-v1.7, SubMaroon/Kitchoon-V3.1-26B-A4B, llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic, google/gemma-4-26B-A4B-it) |
| Formato de pesos | .basalt (runtime Basalt); no compatible con llama.cpp ni derivados |

## Arquitectura y entrenamiento

El modelo subyacente es un merge de tipo MoE con 26B parametros totales y 4B activos por token, construido sobre Google Gemma 4 26B-A4B-it. El merge combina finetunes y abliterations de la comunidad, segun la model card, aunque no se detalla la receta de merge (metodo, capas afectadas, pesos). No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en las etapas de finetune.

La innovacion tecnica del paquete es la integracion del drafter oficial de Google (gemma-4-26B-A4B-it-assistant) para decodificacion especulativa dentro del runtime Basalt. El autor reporta tasas de aceptacion del draft del 60-94% segun el prompt, lo que explica las velocidades de generacion observadas. El drafter no esta afinado para este merge concreto, lo que reduce algo las velocidades de generacion (TG) respecto a lo que se obtendria con un drafter ajustado, pero sigue aportando aceleracion significativa.

## Capacidades

- Generacion de texto en ingles (idiomas adicionales no documentados).
- Razonamiento y conversacion multi-turno heredados de Gemma 4 26B-A4B-it.
- Capacidades de codigo y matematicas propias de la familia Gemma 4 (no verificadas en este merge).
- Decodificacion especulativa integrada mediante el drafter de Google.
- Inferencia acelerada con Basalt, con prefill reportado de 2500-4500 tokens/s.
- Contenido no apto para todas las audiencias (etiqueta not-for-all-audiences), asociado a los finetunes y abliterations del merge.
- Soporte de tool calling, agentes y vision: no disponible en la informacion proporcionada.

## Casos de uso

- Pruebas de inferencia local acelerada: usar el paquete con el runtime Basalt en una GPU consumer de 16 GB para medir throughput y tasa de aceptacion del drafter en distintos tipos de prompt, aprovechando la decodificacion especulativa integrada.
- Evaluacion de merges de la comunidad: comparar este merge de Gemma 4 MoE con el modelo base y con otros merges de la misma familia para decidir cual desplegar en un entorno de investigacion.
- Generacion de texto creativo sin restricciones: el caracter abliterated y la etiqueta not-for-all-audiences lo orientan a experimentacion con contenido que los modelos alineados rechazan, siempre en entornos controlados.
- Prototipado de asistentes conversacionales: su naturaleza MoE con 4B activos permite conversaciones multi-turno con coste computacional contenido en hardware de gama media.
- Benchmarking de runtimes: servir de referencia para comparar Basalt frente a vLLM, llama.cpp u otros motores en la misma GPU, midiendo prefill y generacion.
- Investigacion sobre decodificacion especulativa: analizar como varia la aceptacion del draft (60-94%) segun la longitud y el dominio del prompt con un drafter no afinado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento son mediciones del autor en una RTX 5060 Ti de 16 GB: 80-118 tokens/s en generacion, 2500-4500 tokens/s en prefill, 10,7 GiB en GPU y 5,3 GiB en RAM, con aceptacion del draft del 60-94%.

## Requisitos de hardware

- VRAM estimada: aproximadamente 10,7 GiB en GPU mas 5,3 GiB en RAM en la configuracion probada por el autor (RTX 5060 Ti 16 GB).
- GPU recomendadas: RTX 5060 Ti 16 GB verificada por el autor; se espera que funcione en cualquier GPU con al menos 16 GB de VRAM. Para mayor margen, A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, al menos en RTX 5060 Ti 16 GB con offload parcial a RAM.
- Opciones de despliegue: exclusivamente el runtime Basalt (github.com/jesdga95/basalt). No es compatible con llama.cpp ni derivados (Ollama, LM Studio, etc.).
- Latencia y throughput: 80-118 tokens/s en generacion y 2500-4500 tokens/s en prefill segun el autor, con variacion segun la longitud del prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Koshkasa/RPBizkit-Gemma4-v2-26B-A4B-basalt | 26B | 4B | no disponible | no disponible (derivada apache-2.0) | .basalt | Hugging Face, runtime Basalt |
| RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B | 26B | 4B | no disponible | no disponible | safetensors (presumible) | Hugging Face |
| google/gemma-4-26B-A4B-it | 26B | 4B | no disponible | Gemma (terminos de Google) | safetensors | Hugging Face, amplio ecosistema |
| llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic | 26B | 4B | no disponible | apache-2.0 (segun el autor) | safetensors (presumible) | Hugging Face |

La ventaja del paquete Basalt es la decodificacion especulativa integrada y el rendimiento en hardware consumer; la desventaja es la dependencia de un runtime no estandar y la ausencia de licencia explicita.

## Limitaciones y advertencias

- Licencia no declarada de forma explicita: el autor deriva apache-2.0 de los modelos base, pero la cadena de licencias incluye modelos con acuerdos de uso no comercial y restricciones de edad (ReadyArt/Wicked-Stuff-26B-A4B-v3.0-Final). Verificar antes de cualquier uso comercial.
- Etiqueta not-for-all-audiences: el merge incorpora abliterations y finetunes orientados a contenido sin filtros; no apto para produccion orientada al publico general.
- Riesgo de alucinacion: inherente a los modelos de lenguaje y probablemente acentuado por el merge de multiples finetunes sin evaluacion publicada.
- Sin benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni similares para este merge, por lo que su calidad real es desconocida.
- Compatibilidad restringida: solo funciona con el runtime Basalt; no se puede cargar en llama.cpp, Ollama, LM Studio ni en la mayoria de herramientas estandar.
- Contexto e idiomas no documentados: no se puede planificar un despliegue multilingue o de contexto largo sin verificacion previa.
- Cero adopcion: 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- El drafter no esta afinado para este merge, lo que limita la ganancia de la decodificacion especulativa.

## Enlaces

- Hugging Face: https://huggingface.co/Koshkasa/RPBizkit-Gemma4-v2-26B-A4B-basalt
- Modelo base: https://huggingface.co/RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B
- Drafter de Google: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Runtime Basalt: https://github.com/jesdga95/basalt
- Modelo base de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Merge de referencia (licencia apache-2.0): https://huggingface.co/Naphula/Goetia-26B-A4B-v1.7
- Merge de referencia (licencia apache-2.0): https://huggingface.co/SubMaroon/Kitchoon-V3.1-26B-A4B
- Merge de referencia (licencia apache-2.0): https://huggingface.co/llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic
- Merge con acuerdo legal restrictivo: https://huggingface.co/ReadyArt/Wicked-Stuff-26B-A4B-v3.0-Final
