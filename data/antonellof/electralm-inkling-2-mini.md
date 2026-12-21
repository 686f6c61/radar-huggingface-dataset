# antonellof/ElectraLM-Inkling-2-Mini

## Resumen

ElectraLM-Inkling-2-Mini es un adaptador LoRA (r=16, alpha=32) publicado por el usuario antonellof sobre el modelo base thinkingmachines/Inkling-2-Mini, un modelo MoE multimodal de licencia Apache-2.0. El adaptador transforma el modelo base en un generador de codigo Python con la libreria SKiDL, capaz de convertir descripciones en lenguaje natural de circuitos electronicos en codigo ejecutable que produce netlists reales para KiCad.

El problema que resuelve es la brecha entre la especificacion funcional de un circuito y su definicion esquematica o de PCB: en lugar de dibujar manualmente el esquema, el usuario describe el circuito en lenguaje natural y obtiene codigo SKiDL que, al ejecutarse, genera un fichero `.net` importable en KiCad. Es relevante para flujos de diseno electronico asistido por IA (EDA) y para agentes que automatizan tareas de ingenieria electrica.

El adaptador se entreno con SFT sobre 6.090 ejemplos de circuitos SKiDL con licencias permisivas, con un resultado reportado de loss 0.30 y aproximadamente 92 % de precision de tokens. El repositorio ocupa 0,1 GB y se distribuye en formato safetensors compatible con PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base MoE multimodal; adaptador r=16, alpha=32 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no reporta cifra en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (adaptador y modelo base) |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT sobre thinkingmachines/Inkling-2-Mini, un modelo base descrito en la model card como MoE multimodal con backbone de lenguaje causal solo texto. La clase de carga indicada es `Inkling2LoopForCausalLM`, lo que sugiere un mecanismo de bucle o iteracion interna en la arquitectura del modelo base, aunque no se detallan sus parametros en la informacion disponible.

El entrenamiento consistio en SFT con LoRA de rango 16 y alpha 32 en precision bf16, durante aproximadamente 2 epocas (1.500 pasos) sobre 1 GPU H200. El conjunto de datos son 6.090 ejemplos de circuitos SKiDL (pares lenguaje natural a codigo) procedentes del dataset `AbijahKaj/kicad-netlist-sft-dataset`, filtrados mediante auditoria de licencias para conservar solo material permisivo. No se reporta uso de RLHF ni DPO. El resultado reportado es loss 0.30 y aproximadamente 92 % de precision de tokens.

## Capacidades

- Generacion de codigo Python con SKiDL a partir de descripciones en lenguaje natural de circuitos electronicos.
- Produccion de netlists KiCad ejecutables mediante `generate_netlist()`.
- Asignacion de componentes con valores y footprints SMD (por ejemplo, `Capacitor_SMD:C_0603_1608Metric`, `Resistor_SMD:R_0603_1608Metric`).
- Generacion de texto y razonamiento heredados del modelo base Inkling-2-Mini.
- Soporte de plantilla de chat (`apply_chat_template`) para prompts conversacionales.
- Capacidad multimodal del modelo base (no explotada en este adaptador, entrenado solo con datos de texto).
- Tool calling y entrenamiento agentico (MCP): no incluidos en esta version; la model card indica que es una etapa posterior.

## Casos de uso

- Generacion automatica de esquemas para filtros y circuitos basicos: el modelo convierte "filtro RC paso bajo" en codigo SKiDL con nets, componentes y footprints, que al ejecutarse produce un netlist importable en KiCad, reduciendo el tiempo de prototipado.
- Automatizacion de pipelines EDA: integrado en un script que recibe especificaciones de circuitos y genera netlists versionables en Git, aprovechando que la salida es codigo Python ejecutable y auditable.
- Asistente de diseno para ingenieros electronicos: un chat que traduce requisitos funcionales a topologias SKiDL, ideal para explorar variantes de un circuito antes de dibujar el esquema definitivo.
- Generacion de bancos de pruebas y circuitos de evaluacion: descripciones de circuitos de medida o carga pueden convertirse rapidamente en netlists para simulacion o fabricacion de prototipos.
- Educacion en electronica: estudiantes describen un circuito y obtienen codigo SKiDL comentado y ejecutable, lo que facilita aprender la relacion entre topologia, componentes y netlist.
- Integracion en agentes de diseno con KiCad: el adaptador actua como modulo de generacion de codigo dentro de un agente mayor que valida, ejecuta y verifica el netlist antes de continuar con el layout de PCB.
- Prototipado rapido de placas auxiliares: circuitos de alimentacion, divisores de tension o interfaces simples pueden generarse en segundos y revisarse manualmente antes de pasar a fabricacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la del entrenamiento: loss 0.30 y aproximadamente 92 % de precision de tokens sobre el conjunto de SFT de SKiDL.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador LoRA ocupa 0,1 GB y se suma al modelo base en bf16, cuyo tamano no se detalla en la informacion disponible.
- GPU recomendadas: el entrenamiento se realizo en 1 GPU H200; para inferencia se recomienda una GPU con suficiente VRAM para el modelo base en bf16 (A100, H100 o similar), aunque no se especifica el minimo.
- Cabe en GPU consumer: no disponible; depende del tamano del modelo base Inkling-2-Mini, no reportado.
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained`), `device_map="auto"` y `dtype=torch.bfloat16`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de generacion de codigo SKiDL o adaptadores LoRA equivalentes sobre el mismo modelo base.

## Limitaciones y advertencias

- En la version v0.1 el modelo sobre-genera nets en ocasiones; la salida SKiDL debe pasarse por un linter y ejecutarse antes de usarse.
- Entrenado solo con datos de texto de SKiDL y netlists; no incluye entrenamiento agentico con tool calling (MCP), que se plantea como etapa posterior.
- No es una fuente fiable de especificaciones de datasheet, ratings ni pinouts: debe tratarse como generacion de codigo, no como documentacion tecnica verificada.
- Riesgo de alucinacion en valores de componentes, footprints o conexiones no presentes en los datos de entrenamiento.
- Idiomas soportados no disponibles; el conjunto de entrenamiento es en ingles.
- Licencia Apache-2.0 en adaptador y modelo base, permisiva para uso comercial, pero sin garantias.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/antonellof/ElectraLM-Inkling-2-Mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: `AbijahKaj/kicad-netlist-sft-dataset` (referenciado en la model card; no se proporciona URL directa)
