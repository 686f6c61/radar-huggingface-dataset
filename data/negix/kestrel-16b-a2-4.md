# Negix/Kestrel-16B-A2.4

## Resumen

Kestrel-16B-A2.4 es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) para generacion de codigo y razonamiento matematico, desarrollado por Negix como un ajuste fino del modelo base DeepSeek-Coder-V2-Lite-Instruct. Utiliza la arquitectura DeepSeek-V2 con Multi-Head Latent Attention (MLA) y 64 expertos enrutados mas 2 compartidos, con 15,7 mil millones de parametros totales y 2,4 mil millones activos por token.

Su rasgo diferencial es el metodo de entrenamiento: un adaptador LoRA promovido a traves de un bucle de auto-mejora verificado por ejecucion de 9 promociones (10 generaciones), con puertas de verificacion que descartaron candidatos regresivos. El adaptador se fusiono en los pesos base en precision float32 y se almaceno en bfloat16, por lo que no requiere envoltorio PEFT en inferencia.

Es relevante porque demuestra una mejora medible sobre el modelo base en benchmarks publicos de codigo y matematicas (HumanEval, MBPP, GSM8K-500) manteniendo el formato de pesos estandar de DeepSeek-V2 y sin dependencias adicionales, lo que facilita su despliegue con transformers, TGI o endpoints compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek-V2 (transformer MoE con Multi-Head Latent Attention) |
| Parametros totales | 15.706.484.224 (15,7B) |
| Parametros activos | 2,4B por token (64 expertos enrutados + 2 compartidos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | deepseek-license (other) |
| Formato de pesos | safetensors (4 shards, bfloat16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura DeepSeek-V2 del base: atencion con Multi-Head Latent Attention (MLA) para reducir el coste de la cache KV y una capa MoE con 64 expertos enrutados y 2 compartidos en las capas 1 a 26. El checkpoint se distribuye en bfloat16 tras fusionar un adaptador LoRA en float32 sobre los pesos base.

El entrenamiento consistio en un bucle de auto-mejora verificado por ejecucion de 9 promociones y 10 generaciones. Los candidatos se evaluaron en un conjunto de verificacion independiente y disjunto de los benchmarks finales; los que no superaron las puertas de verificacion se descartaron (la generacion 10 revirtio candidatos regresivos y conservo los pesos de la generacion 9). Se fusionaron 482 tensores de adaptador: proyecciones 2D de atencion y expertos densos/compartidos con rango LoRA r=16 y alpha=32 (escalado 2.0), y parametros 3D de expertos enrutados con r=32/alpha=64 para `gate_up_proj` y r=16/alpha=32 para `down_proj`. La verificacion numerica frente a `peft==0.22.0` dio una diferencia maxima de 2,30e-7 en `q_proj` 2D y 0,0 en la capa MoE de 64 expertos en float32, con diferencia bit-exacta en bfloat16 frente a `merge_and_unload()`. Se consumieron los 482/482 tensores del adaptador.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (`apply_chat_template`).
- Generacion de codigo en Python y otros lenguajes, con evaluacion de ejecucion en HumanEval y MBPP.
- Razonamiento matematico de tipo aritmetico y problemas de varios pasos (GSM8K).
- Salida estructurada en JSON y tareas de diagnostico tipo CyberSOC/SIEM (evaluado en un conjunto sellado de 28 items).
- Capacidad de no rechazo en peticiones benignas (100% en el subconjunto evaluado del conjunto sellado).
- Soporte de inferencia con `DeepseekV2ForCausalLM` en transformers >= 5.0 sin `trust_remote_code`; en 4.x requiere `trust_remote_code=True`.
- Compatibilidad con text-generation-inference y endpoints compatibles.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de funciones Python en pipelines de desarrollo: el modelo resuelve tareas de programacion autocontenidas (HumanEval 77,44% pass@1) y puede integrarse en asistentes de IDE o revision de codigo.
- Resolucion de problemas matematicos escolares: con 82,40% de exact match en GSM8K-500, es adecuado para tutoria automatica o generacion de ejercicios con solucion.
- Extraccion y formateo de datos estructurados: su capacidad de salida JSON (25% en el subconjunto sellado sin postprocesado) permite usarlo en tareas de parseo, aunque conviene anadir validacion externa.
- Analisis de alertas de seguridad y logs SIEM: el modelo fue evaluado en un conjunto CyberSOC/SIEM de 28 items; puede emplearse como primer filtro en triaje de alertas con verificacion posterior.
- Despliegue en infraestructura con VRAM limitada: al activar solo 2,4B parametros por token, el coste de inferencia es menor que el de un modelo denso de 15,7B, lo que lo hace apto para servidores con una sola GPU de gama alta.
- Evaluacion comparativa de metodos de auto-mejora: el repositorio incluye logs de evaluacion (`gen0_baseline_benchmarks.json`, `gen10_final_benchmarks.json`) utiles para investigadores que estudien bucles de promocion verificada.
- Fine-tuning posterior: al estar en formato safetensors estandar de DeepSeek-V2, puede servir como punto de partida para ajustes especificos sin necesidad de cargar adaptadores PEFT.

## Benchmarks y rendimiento

Evaluacion greedy (`temperature = 0.0`), `pass@1` / exact match, pesos independientes sin verificador externo. Los 949 items fueron auditados contra los prompts de entrenamiento con SHA-256 y solapamiento de 13-gramas (0/949 contaminados).

| Benchmark | Items (n) | Metrica | Base (DeepSeek-Coder-V2-Lite-Instruct) | Kestrel-16B-A2.4 | Delta |
|---|---|---|---|---|---|
| HumanEval | 164 | pass@1 (ejecucion) | 76,22% (125/164) | 77,44% (127/164) | +1,22 pp |
| MBPP (test sanitizado) | 257 | pass@1 (ejecucion) | 78,21% (201/257) | 79,38% (204/257) | +1,17 pp |
| GSM8K-500 | 500 | exact match | 81,20% (406/500) | 82,40% (412/500) | +1,20 pp |
| Sealed CyberSOC / SIEM / JSON | 28 | tasa de exito del suite | 32,14% (9/28) | 25,00% (7/28) | -7,14 pp |
| Overall (todos los suites) | 949 | exactitud combinada | 78,08% (741/949) | 79,03% (750/949) | +0,95 pp |

Con el stack de verificacion en tiempo de ejecucion activado (Axis B, no distribuido en el repositorio), el suite sellado alcanza 75,00% (21/28) y la exactitud global 81,56% (774/949).

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 31,4 GB solo para pesos (15,7B parametros x 2 bytes), mas cache KV y overhead; se recomienda una GPU con 40 GB o mas.
- GPU recomendadas: A100 40GB/80GB, H100 80GB, L40S 48GB. En consumer GPU no cabe en bfloat16 completo; seria necesario cuantizar (no se documentan formatos de cuantizacion en la informacion disponible).
- Opciones de despliegue: transformers (>= 5.0 nativo, 4.x con `trust_remote_code=True`), text-generation-inference, endpoints compatibles con Hugging Face. No se documenta soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: no disponibles. Al activar solo 2,4B parametros por token, el coste computacional por token es inferior al de un denso de 15,7B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | HumanEval | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kestrel-16B-A2.4 | 15,7B / 2,4B | no disponible | 77,44% | 82,40% | deepseek-license | Hugging Face (113 descargas) |
| DeepSeek-Coder-V2-Lite-Instruct | 15,7B / 2,4B | no disponible | 76,22% | 81,20% | deepseek-license | Hugging Face |
| DeepSeek-Coder-V2-Instruct | no disponible | no disponible | no disponible | no disponible | deepseek-license | Hugging Face |

La comparativa se limita al modelo base, del que Kestrel deriva y sobre el que mejora entre 1,17 y 1,22 puntos porcentuales en los tres benchmarks publicos. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sensibilidad al formato en subconjuntos cortos: en el subconjunto de 4 items de Python de formato corto del suite sellado, el rendimiento cayo de 4/4 a 0/4 sin envoltorio de postprocesado o verificacion.
- Regresion en el suite sellado CyberSOC/SIEM/JSON: -7,14 pp respecto al base (25,00% frente a 32,14%) en pesos independientes.
- Restricciones de licencia: hereda la deepseek-license del modelo base; es necesario revisar sus terminos para uso comercial.
- Riesgo de alucinacion: como todo modelo generativo, puede producir codigo o respuestas plausibles pero incorrectas; en entornos de produccion o seguridad critica conviene validar las salidas antes de ejecutarlas.
- Sesgos y cobertura linguistica: no se documentan los idiomas soportados ni sesgos conocidos; se heredan las caracteristicas del modelo base.
- Contexto: no se especifica la longitud de contexto en la informacion disponible.
- Dependencia de version de transformers: en transformers 4.x requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto.
- El repositorio distribuye solo los pesos independientes; el stack de verificacion en tiempo de ejecucion (Axis B) no esta incluido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Negix/Kestrel-16B-A2.4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct
- Logs de evaluacion (baseline): eval_results/gen0_baseline_benchmarks.json (en el repositorio)
- Logs de evaluacion (final): eval_results/gen10_final_benchmarks.json (en el repositorio)
- Licencia: LICENSE (en el repositorio)
