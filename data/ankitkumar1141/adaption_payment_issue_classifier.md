# Ankitkumar1141/adaption_payment_issue_classifier

## Resumen

`adaption_payment_issue_classifier` es un adaptador LoRA publicado por el usuario Ankitkumar1141 sobre el modelo base `Qwen/Qwen3.5-2B`. Se trata de un ajuste fino supervisado (SFT) orientado a la clasificacion de incidencias de pago dentro de un dominio de finanzas personales, generado con la plataforma AutoScientist de Adaption Labs. El repositorio contiene unicamente los pesos del adaptador (0,1 GB), no el modelo completo.

El adaptador se entrena con rango LoRA 16 y alpha 32 sobre todas las proyecciones lineales del transformer (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), lo que permite especializar un modelo de 2B parametros con un coste de entrenamiento muy bajo. Su relevancia practica es limitada: el conjunto de datos de entrenamiento es pequeno (894 filas), la evaluacion publicada es minima (una unica tasa de victoria del 50% frente al modelo base en el dominio personal-finance) y el repositorio no registra descargas ni valoraciones.

Al estar construido sobre Qwen3.5-2B y usar PEFT, el adaptador es ligero, portable y desplegable en GPU de consumo, pero debe considerarse un experimento de ajuste fino mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-2B) con adaptador LoRA PEFT |
| Parametros totales | No disponible (modelo base de 2B; el adaptador LoRA r=16 no reporta conteo) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-2B) |
| Tipos de cuantizacion | No disponible; el adaptador se guarda en FP32 sin cuantizar |
| Idiomas soportados | Ingles (en), hindi (hi), frances (fr) |
| Licencia | other (heredada del modelo base; consultar condiciones de Qwen3.5-2B) |
| Formato de pesos | safetensors (adaptador LoRA PEFT); requiere el modelo base Qwen/Qwen3.5-2B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-2B`, un transformer decoder-only de 2B parametros. El ajuste se realiza mediante LoRA con rango 16, alpha 32, dropout 0 y modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento usa SFT en precision mixta BF16 con pesos maestros FP32, y el adaptador se exporta directamente en FP32 sin cuantizacion.

Los hiperparametros registrados incluyen 1 epoca, learning rate 5e-5, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0, `max_grad_norm` 1 y `train_on_inputs` desactivado. El conjunto de datos tiene 894 filas en formato chat, con una distribucion de dominios muy sesgada: personal-finance 63%, technology 16%, transportation 7%, legal 5%, how-to 4%, product-advice 2%, corporate-business 1%, other 1%, governance 1% y trazas residuales de travel y fashion-beauty. No se documentan tecnicas adicionales como RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto y clasificacion de incidencias de pago en el dominio de finanzas personales.
- Ajuste especializado sobre el modelo base mediante adaptador LoRA, con posibilidad de fusionar pesos (`merge_and_unload`) para inferencia mas rapida.
- Soporte multilingue limitado a los idiomas declarados (en, hi, fr), heredado del modelo base.
- Formato de datos de chat, compatible con el pipeline `text-generation` de Transformers.
- No se documenta soporte explicito de tool calling, agentes, vision, audio ni modo de razonamiento.
- Capacidades generales de Qwen3.5-2B (razonamiento, codigo, matematicas) no verificadas en esta ficha al no aportarse datos.

## Casos de uso

- Clasificacion de tickets de soporte sobre pagos: el adaptador puede etiquetar incidencias (cobros duplicados, rechazos de tarjeta, reembolsos) en un flujo de atencion al cliente, aprovechando el ajuste sobre el dominio personal-finance.
- Triaje automatico en mesas de ayuda financiera: enrutar conversaciones entrantes hacia el equipo adecuado segun el tipo de problema de pago detectado.
- Enriquecimiento de registros de reclamaciones: generar una categoria y un resumen breve para cada reclamacion antes de almacenarla en un CRM.
- Prototipado rapido de clasificadores de dominio: servir como base para experimentar con LoRA sobre Qwen3.5-2B en entornos con recursos limitados.
- Analisis de conversaciones multilingues (en, hi, fr): clasificar incidencias en ingles, hindi o frances en un unico modelo.
- Filtrado previo en pipelines de datos: descartar o marcar mensajes que no correspondan a incidencias de pago antes de un procesamiento posterior.
- Evaluacion comparativa de adaptadores: usar el repositorio como referencia para medir el efecto de LoRA r=16 sobre un modelo de 2B en tareas de clasificacion.

## Benchmarks y rendimiento

Unica metrica publicada en la model card:

| Dominio | Win rate frente al modelo base |
|---|---|
| personal-finance | 50% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La tasa de victoria del 50% en personal-finance indica que el adaptador no supera de forma consistente al modelo base en la evaluacion realizada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ser un adaptador sobre Qwen3.5-2B, la inferencia depende del modelo base (aproximadamente 4-5 GB en FP16/BF16 y menos con cuantizacion, aunque no se aportan cifras oficiales).
- GPU recomendadas: no disponible; por tamano del modelo base, cabe en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090.
- Cabe en GPU de consumo: si, siempre que se cargue el modelo base Qwen3.5-2B junto con el adaptador.
- Opciones de despliegue: Transformers + PEFT (documentado en la model card con `PeftModel.from_pretrained` y `merge_and_unload`); vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_payment_issue_classifier | Base 2B + LoRA r=16 | No disponible | Win rate 50% vs base en personal-finance | other | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Referencia base | Qwen (segun modelo base) | Hugging Face |
| Alternativas de clasificacion de dominio | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion suficiente para comparar con modelos equivalentes de clasificacion de incidencias de pago.

## Limitaciones y advertencias

- Conjunto de entrenamiento muy pequeno (894 filas) y fuertemente sesgado hacia personal-finance (63%), lo que limita la generalizacion a otros dominios.
- Evaluacion minima: solo se publica una tasa de victoria del 50% frente al modelo base, sin metricas de precision, recall, F1 ni evaluacion en conjuntos externos.
- Riesgo de alucinacion y de clasificaciones erroneas en casos fuera de distribucion, especialmente en dominios con representacion residual (travel, fashion-beauty).
- Licencia "other": es necesario revisar las condiciones del modelo base Qwen3.5-2B y del adaptador antes de cualquier uso comercial.
- No se documentan sesgos conocidos ni restricciones de contexto especificas del adaptador.
- El adaptador se guarda en FP32; para produccion conviene fusionarlo con el modelo base y evaluar cuantizacion.
- Repositorio sin descargas ni valoraciones: no hay evidencia de uso en produccion ni de validacion por la comunidad.
- El pipeline de Hugging Face no esta definido en los metadatos, por lo que la integracion debe hacerse manualmente con Transformers y PEFT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ankitkumar1141/adaption_payment_issue_classifier
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Plataforma Adaption: https://adaptionlabs.ai
