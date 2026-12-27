# HezyyyCode/lithium-guard-1.0-qwen2.5-1.5b

## Resumen

Lithium Guard 1.0 es un adaptador LoRA (QLoRA de 4 bits) sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, desarrollado por el usuario HezyyyCode y publicado en Hugging Face bajo licencia MIT. Su proposito declarado es la clasificacion binaria de contenido en chino: detectar si un texto contiene lenguaje toxico o inapropiado (insultos, ataques, discriminacion, amenazas) frente a texto normal, devolviendo etiquetas 0 o 1 en formato generativo.

La pieza clave que debe conocer cualquier evaluador es que el autor la etiqueta explicitamente como version v1.0 de "smoke test". Es decir, el adaptador se entreno con un conjunto minimo de ejemplos y su unico objetivo fue validar que el flujo completo de QLoRA (entrenamiento, guardado y carga para inferencia) funciona de extremo a extremo. El propio autor advierte que el modelo no se entreno sobre un corpus formal de toxicidad en chino y que sus resultados carecen de valor real para moderacion.

A nivel tecnico, el adaptador ocupa unos 0,1 GB en el repositorio y requiere cargar conjuntamente el modelo base Qwen2.5-1.5B-Instruct. El contexto heredado del base (32 768 tokens en Qwen2.5) no se modifica por el adaptador, pero la tarea efectiva es muy simple: una salida de uno o dos tokens. Su relevancia actual es, por tanto, metodologica: sirve como plantilla reproducible de QLoRA para clasificacion de texto en chino, no como herramienta de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) + adaptador LoRA sobre modulos de atencion y MLP |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen2.5-1.5B-Instruct tiene 1,5 mil millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No especificada en la ficha; el base Qwen2.5-1.5B-Instruct soporta 32 768 tokens |
| Tipos de cuantizacion | Entrenamiento en QLoRA 4 bits; inferencia en float16 segun el codigo del autor; otras cuantizaciones no indicadas |
| Idiomas soportados | Chino (zh) segun la model card y los tags |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

Detalles adicionales del adaptador: LoRA con `r=16`, `lora_alpha=16`, `lora_dropout=0.05`, aplicado a `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. Entrenado en una GPU Kaggle T4. Tamano del repositorio: 0,1 GB.

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5 mil millones de parametros con atencion causal y el formato de chat ChatML de Qwen. El ajuste se realizo mediante QLoRA en 4 bits, que congela los pesos del base en precision reducida e introduce matrices de bajo rango (rango 16) en las proyecciones de atencion y de MLP. Esto reduce drasticamente la memoria necesaria durante el entrenamiento y permite afinar el modelo en hardware modesto como una T4 de 16 GB.

El entrenamiento se limita a un conjunto de "pocos ejemplos" (few-shot) con el objetivo declarado de validar el pipeline. No se han publicado el numero de tokens, la composicion del dataset, el regimen de optimizacion (learning rate, epochs, batch size) ni si hubo etapas de RLHF o DPO. La salida se formula como generacion de un unico token 0 o 1 con un system prompt fijo en chino que instruye al modelo a actuar como revisor de seguridad de contenido y responder solo con 0 o 1. No hay innovaciones tecnicas destacables mas alla del uso de PEFT.

## Capacidades

- Clasificacion binaria de texto en chino: devuelve 0 para texto normal y 1 para texto con lenguaje inapropiado (insultos, ataques, discriminacion, amenazas).
- Salida generativa controlada: el system prompt restringe la respuesta a un unico caracter 0 o 1 (en el codigo de ejemplo se fija `max_new_tokens=4` y `do_sample=False`).
- Hereda el resto de capacidades generales del modelo base (generacion de texto, razonamiento basico, codigo, matematicas), aunque el ajuste LoRA puede degradar o sesgar estas capacidades fuera de la tarea de clasificacion.
- Capacidad multilingue limitada: la model card solo declara chino; Qwen2.5 tiene soporte multilingue amplio, pero el adaptador solo se ha entrenado con ejemplos en chino.
- No se ha documentado soporte de tool calling, function calling, agentes, modo razonamiento (ni etiquetas think) ni capacidades multimodales para este adaptador.

## Casos de uso

- Validacion de pipelines de QLoRA: sirve como proyecto de referencia para comprobar que un flujo completo (cuantizacion 4 bits, PEFT, guardado del adaptador, carga con PeftModel) se ejecuta correctamente en una T4 o GPU consumer.
- Prototipado academico de moderacion en chino: permite experimentar con la formulacion de prompts y el formato de salida antes de invertir en un entrenamiento completo con un corpus etiquetado.
- Pruebas unitarias de infraestructura de inferencia: al ser un modelo pequeno y rapido, util para verificar integraciones con transformers o vLLM en entornos de CI que no quieran descargar modelos grandes.
- Ajuste de umbrales y formato de salida: permite ensayar postprocesado (parseo del token 0/1, confianza por logprobs, politicas de fallback) en una aplicacion de moderacion, sin usar los resultados como senal real.
- Demo educativa de deteccion de toxicidad: ejemplo minimo para mostrar en talleres o cursos como se construye un clasificador generativo con LoRA sobre un LLM pequeno en chino.
- Punto de partida para reentrenamiento: el prompt del sistema, la definicion de etiquetas y la configuracion LoRA (r=16, alpha=16, modulos objetivos) pueden reutilizarse tal cual con un corpus real de moderacion en chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con el modelo base en float16, aproximadamente 3 a 4 GB; con cuantizacion 4 bits (como en el entrenamiento) puede bajar a 1,5-2,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento se realizo en una Kaggle T4 (16 GB).
- Cabe en GPU consumer: si, en GTX 1660 Super (6 GB) o superiores, y en RTX 3060/4060 o superiores sin problema.
- Opciones de despliegue: `transformers` + `peft` (metodo indicado por el autor). No se ha documentado soporte directo con vLLM, llama.cpp, Ollama o TGI, aunque PEFT es compatible con varios frameworks si se fusiona el adaptador en el modelo base.
- Latencia y throughput: no disponibles; al ser un modelo 1,5B, en una T4 se espera una inferencia de pocos milisegundos por muestra con `max_new_tokens=4`, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| Lithium Guard 1.0 (este modelo) | Base 1,5B + LoRA r=16 | No especificado (heredado 32 768) | Clasificacion toxico/no toxico en chino | MIT | Smoke test, no para produccion |
| Modelos de toxicidad dedicados (p. ej. Detoxify / unitary) | Decenas a centenas de millones | 512 tokens aprox. | Clasificacion multietiqueta en varios idiomas | MIT o Apache-2.0 | Produccion, pero datos de tamano y versiones no disponibles |
| Qwen2.5-1.5B-Instruct sin ajustar | 1,5B | 32 768 | LLM generalista | Apache-2.0 o similar en el base | Modelo base |
| Adaptadores LoRA especificos de moderacion en Hugging Face | Variable | Variable | Clasificacion de contenido | Variable | no disponible (no hay datos comparables en la informacion) |

No se dispone de resultados de benchmarks del modelo que permitan una comparacion cuantitativa fiable con alternativas.

## Limitaciones y advertencias

- Estado de smoke test: el propio autor advierte que no debe usarse en produccion ni como referencia de moderacion, porque el entrenamiento se hizo con pocos ejemplos y sin un corpus formal de toxicidad en chino.
- Alto riesgo de alucinacion y de salida fuera de formato: aunque se pide responder solo 0 o 1, un modelo generativo de 1,5B puede devolver otros textos; el codigo de ejemplo lo mitiga con `max_new_tokens=4` y decodificacion greedy, pero no garantiza el formato.
- Sesgo de idioma: solo se declara chino; no hay evaluacion en otros idiomas y se desconocen sesgos frente a dialectos, jergas o chino simplificado frente a tradicional.
- Falsos positivos y falsos negativos desconocidos: no hay matriz de confusion ni metricas (precision, recall, F1) publicadas.
- Licencia MIT compatible con uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tiene su propia licencia que debe verificarse antes de redistribuciones; no se detalla en la ficha.
- No hay documentacion sobre comportamiento con entradas muy largas, textos mixtos (chino + otros idiomas) ni ataques adversariales dirigidos a evadir la clasificacion.
- Al ser un adaptador PEFT, se requiere cargar el modelo base y el adaptador de forma conjunta; no se distribuye como peso fusionado ni en GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/HezyyyCode/lithium-guard-1.0-qwen2.5-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
