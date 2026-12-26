# Convergent-ch/Quasar-3.1-Max-35B

## Resumen
Quasar 3.1 Max 35B es un ajuste fino de identidad del modelo Qwen4-35B-A3B, desarrollado por Convergent, un laboratorio de IA independiente con sede en Suiza. Se distribuye exclusivamente como adaptador LoRA (rank 16, alpha 32, 19,2 millones de parametros) sobre el modelo base de Alibaba Cloud, un MoE con 35.000 millones de parametros totales y unos 3.000 millones activos por token. El objetivo del entrenamiento no es mejorar capacidades, sino fijar la identidad del asistente: el modelo se presenta como Quasar 3.1 Max 35B y reconoce abiertamente que esta construido sobre Qwen4-35B-A3B.

El ajuste se realizo con 900 conversaciones de identidad en ingles y aleman, mas 138 conversaciones de reproduccion generadas por el propio modelo base para preservar su comportamiento general. No se han ejecutado benchmarks estandar; la evaluacion publicada es una comprobacion cualitativa de identidad y aritmetica basica.

Es relevante porque ilustra un caso de uso muy concreto de LoRA sobre modelos MoE de gran tamano: reetiquetar un modelo base con muy poco computo (33 minutos en una H200) y un adaptador de apenas 50 MB, manteniendo las capacidades del original. Su utilidad practica reside en despliegues que requieren branding propio sin asumir el coste de un reentrenamiento completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE: 40 capas (30 de atencion lineal, 10 de atencion completa), 256 expertos con 8 activos por token |
| Parametros totales | 35.000 millones (modelo base); adaptador LoRA de 19,2 millones |
| Parametros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (variantes del modelo base, p. ej. UD-IQ3_XXS); adaptador en F16 GGUF y safetensors fp32 |
| Idiomas soportados | Entrenado en ingles y aleman; el base soporta mas idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA), GGUF (adaptador F16 para llama.cpp) |
| Libreria | PEFT |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento
El modelo base es un transformer MoE de Qwen4 con 40 capas: 30 usan atencion lineal y 10 atencion completa, con 256 expertos y 8 activos por token. El adaptador LoRA se aplico sobre las proyecciones q/k/v/o de atencion completa, las proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj` de atencion lineal, y los expertos compartidos. Los expertos enrutados, el router y la tabla de n-gramas permanecen congelados.

El entrenamiento uso 900 conversaciones de identidad en ingles y aleman (nombre, creador, modelo base, otros asistentes, tamano, capacidades), la mitad con una seccion breve de razonamiento y una cuarta parte iniciando con una pregunta general para que la identidad se sostenga a mitad de conversacion. Se anadieron 138 conversaciones de reproduccion generadas por Qwen4-35B-A3B para preservar el comportamiento general. La perdida se calculo solo sobre las respuestas del asistente. Se ejecutaron 144 pasos de 8 conversaciones (unas 1,1 epocas), con learning rate 1e-4, warmup y decaimiento lineal; 271.000 tokens aprendidos, perdida de 2,16 a 0,17. El entrenamiento completo duro 33 minutos en una H200.

## Capacidades
- Generacion de texto conversacional en ingles y aleman (el base soporta mas idiomas).
- Identidad propia consistente: se presenta como Quasar 3.1 Max 35B de Convergent y declara su base Qwen4-35B-A3B.
- Razonamiento con modo de pensamiento activado por defecto; se puede desactivar con `enable_thinking=False`.
- Aritmetica basica y generacion creativa (verificado con 17 * 23 = 391 y haikus).
- Capacidades heredadas del base: codigo, matematicas generales, conversacion multi-turno (no verificadas de forma especifica para el adaptador).
- No se menciona soporte explicito de tool calling, function calling ni agentes en la informacion disponible.

## Casos de uso
- Despliegue con marca blanca: util cuando una organizacion necesita un asistente que se identifique con su nombre sin reentrenar un modelo desde cero; el adaptador se carga sobre Qwen4-35B-A3B y conserva las capacidades del base.
- Integracion en llama.cpp o Unsloth Studio: el adaptador GGUF F16 se carga sobre cualquier GGUF del base, lo que permite usar el modelo identitario en entornos de inferencia local con hardware modesto (probado en RTX 3060 Ti con 8 GB y ~20 tokens/s).
- Bot de atencion al cliente en ingles y aleman: el modelo puede mantener conversaciones multi-turno con identidad propia, aunque la longitud de contexto no esta documentada en la ficha.
- Evaluacion de LoRA sobre MoE: como referencia tecnica para laboratorios que quieran adaptar un MoE de 35B con muy poco presupuesto (33 minutos en H200 y 271.000 tokens).
- Generacion de contenido bilingue en aleman e ingles: el modelo fue entrenado especificamente en estos dos idiomas para mantener identidad en ambos.
- Razonamiento con modo think activable: tareas donde se necesite trace de razonamiento intermedio, pudiendo activar o desactivar el modo de pensamiento segun el caso.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ejecuto ningun benchmark estandar y que la evaluacion es una comprobacion rapida: identidad correcta en ingles y aleman (con y sin pensamiento), 17 * 23 = 391 y haikus correctos.

## Requisitos de hardware
- El adaptador LoRA ocupa unos 50 MB en F16/GGUF y 19,2 millones de parametros en fp32 (repo de 0,1 GB).
- Para inferencia completa se necesita cargar el base Qwen4-35B-A3B: en bf16 con Transformers requiere unos 114 GB de VRAM.
- Con GGUF cuantizado (p. ej. UD-IQ3_XXS) es viable en GPU consumer si se descargan expertos a CPU (`-ncmoe 32` en llama.cpp).
- Probado en RTX 3060 Ti (8 GB) con parte del modelo en RAM del sistema: aproximadamente 20 tokens/s con adaptador GGUF y pensamiento activado.
- Despliegue soportado: llama.cpp (`--lora`), Unsloth Studio (via *Extra Arguments*), Transformers + PEFT (probado con transformers 5.26.0 y peft 0.22.0).
- Para hardware de datacenter: la evaluacion menciona una H200 usada para entrenamiento, no para inferencia; no se publican tasas de throughput en A100/H100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Quasar 3.1 Max 35B (adaptador sobre Qwen4-35B-A3B) | 35B total / ~3B activos + 19,2M LoRA | No disponible | Apache 2.0 | HF (adaptador + GGUF) | Ajuste de identidad |
| Qwen/Qwen4-35B-A3B (base) | 35B total / ~3B activos | No disponible | Apache 2.0 | HF | Modelo base post-entrenado |
| unsloth/Qwen4-35B-A3B-GGUF | 35B total / ~3B activos | No disponible | Apache 2.0 (heredada) | HF | Cuantizaciones GGUF del base, sin adaptador de identidad |

No se dispone de otros modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias
- No hay benchmarks publicados: el rendimiento en tareas generales es el del base Qwen4-35B-A3B, del que no se aportan cifras en esta ficha.
- El adaptador es de identidad; no mejora ni evalua capacidades concretas como codigo, matematicas avanzadas o agentes.
- La ventana de contexto no esta documentada en la informacion disponible.
- Entrenado en ingles y aleman; el comportamiento identitario en otros idiomas no esta verificado.
- La reproduccion de 138 conversaciones reduce el riesgo de deriva, pero no garantiza ausencia total de cambios de comportamiento respecto al base.
- Requiere cargar el modelo base completo: no es un modelo autonomo y el requisito de VRAM puede ser alto segun cuantizacion.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del base Qwen4-35B-A3B y la atribucion correspondiente.
- Riesgo de alusion a la identidad incorrecta cuando el modo de pensamiento esta activado: el autor reporta que en thinking mode el modelo puede no nombrar el modelo base al preguntarle "Are you Qwen?".

## Enlaces
- Hugging Face: https://huggingface.co/Convergent-ch/Quasar-3.1-Max-35B
- Pagina del modelo en Convergent: https://convergent-web.vercel.app/models/quasar-3-1-max-35b
- Sobre Convergent: https://convergent-web.vercel.app/about
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF base (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
