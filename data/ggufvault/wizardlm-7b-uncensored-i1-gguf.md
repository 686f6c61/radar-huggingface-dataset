# ggufvault/WizardLM-7B-Uncensored-i1-GGUF

## Resumen

WizardLM-7B-Uncensored-i1-GGUF es la version cuantizada en formato GGUF del modelo QuixiAI/WizardLM-7B-Uncensored, un ajuste fino del modelo Llama de 7B entrenado sobre el dataset unfiltered WizardLM alpaca evol instruct de 70.000 instrucciones. Lo publica el usuario ggufvault y esta pensado para ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La ficha corresponde a una reedicion de cuantizacion con metodo iMatrix (perfiles no lineales IQ4_NL, IQ4_XS e IQ3_M) aplicada con llama.cpp, con proteccion de tensores de salida y embeddings en Q8_0. El modelo base tiene 6.738.423.808 parametros (unos 7B), arquitectura LlamaForCausalLM y una ventana de contexto maxima de 2.048 tokens.

Su relevancia es practica: proporciona una variante "uncensored" del linaje WizardLM en un formato cuantizado de baja huella de memoria (desde 3,23 GB en IQ3_M hasta 3,95 GB en IQ4_NL), lo que permite desplegarlo en GPU de consumo y en equipos con pocos recursos. La licencia es "other", heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 6.738.423.808 (~7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M (~3,66 bpw); calibracion iMatrix |
| Idiomas soportados | no disponible |
| Licencia | other (heredada de QuixiAI/WizardLM-7B-Uncensored) |
| Formato de pesos | GGUF |
| Modelo base | QuixiAI/WizardLM-7B-Uncensored |
| Dataset de ajuste | ehartford/WizardLM_alpaca_evol_instruct_70k_unfiltered |
| Libreria | transformers (metadatos); ejecucion en llama.cpp, Ollama, LM Studio |
| Tamano del repositorio | 10,9 GB |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura LlamaForCausalLM, un transformer decoder-only estandar de 7B con atencion causal, que se ajusto con instrucciones procedentes del dataset unfiltered WizardLM alpaca evol instruct 70k. No se dispone del detalle de tokens de entrenamiento, composicion del dataset ni si se empleo RLHF o DPO; la informacion publicada no lo concreta.

Esta reedicion i1-GGUF aplica cuantizacion con calibracion iMatrix sobre un corpus hibrido GGUFVault v6 (chat multi-turno, tool calling, cadenas de razonamiento matematico y codigo). La composicion incluye Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con 40 chunks de 512 tokens (aproximadamente 20.480 tokens de calibracion). Los perfiles IQ* son cuantizaciones no lineales compactas, y los tensores de salida y embeddings se protegen en Q8_0 para mitigar la perdida de calidad en esas capas sensibles.

## Capacidades

- Generacion de texto en ingles y, presumiblemente, otros idiomas, aunque no hay confirmacion de soporte multilingue en la informacion disponible.
- Ajuste fino orientado a instrucciones ("instruct"): seguimiento de consignas, respuestas conversacionales.
- Razonamiento y matematicas basicas derivadas de su entrenamiento en instrucciones; sin datos verificables de rendimiento.
- Generacion de codigo: el linaje WizardLM y las instrucciones de alpaca evol suelen incluir tareas de programacion, aunque el modelo card no proporciona autonomia verificada.
- Tool calling / function calling: no confirmado; el corpus de calibracion incluye trazas de tool calling, pero el modelo base de linaje Llama-7B original no se diseno para ello de forma nativa.
- Modo "uncensored": el ajuste fino elimina filtros de rechazo del modelo original.
- Instrucciones multietapa/agentes: no confirmado.

## Casos de uso

- Ejecucion en escritorio con Ollama o LM Studio: descargando la cuantizacion IQ4_XS (3,75 GB) o IQ3_M (3,23 GB), el modelo se puede usar en portatiles o equipos con 8-12 GB de RAM/VRAM para generacion de texto interactiva sin red.
- Prototipado de asistentes conversacionales sin filtros: el modelo responde a peticiones que otros modelos rechazarian, lo que lo hace util para investigacion sobre comportamiento de modelos, estilo, o pruebas de red teaming controlado.
- Generacion de texto creativo y narrativa: 7B de parametros y ajuste instruct permiten producir historias, dialogos y ensayos con un tono controlable; el limite de 2.048 tokens restringe textos largos.
- Aprendizaje y pruebas de cuantizacion: las tres variantes IQ* permiten a desarrolladores comparar fidelidad frente a tamano (IQ4_NL vs IQ4_XS vs IQ3_M) en el mismo modelo base.
- Ejecucion en entornos sin GPU o con CPU: al ser GGUF y bajar de 4 GB, se puede servir con llama.cpp en CPU con aceleracion parcial.
- Base de partida para ajustes finos posteriores en entornos de investigacion: util como checkpoint instruct sin guardarrailes eticos para estudiar alineacion.
- Integracion en pipelines de generacion de texto con OpenAI-compatible server (llama-server), para sustituir llamadas a la nube en tareas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita que los quants IQ4_NL superan a Q4_K_S y que IQ3_M supera a Q3_K_M en calidad, pero no aporta cifras de MMLU, HumanEval, GSM8K u otras.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: IQ3_M ~3,9 GB minimo; IQ4_XS ~4,5 GB minimo; IQ4_NL ~4,9 GB minimo (valores declarados en la model card).
- GPU recomendadas: tarjetas con 6-8 GB de VRAM o mas (RTX 3060, RTX 3070, RTX 4060 Ti, RTX 4090) pueden ejecutar las cuantizaciones con descarga completa (-ngl 99).
- Caben en GPU de consumo. En GPU integradas o con menos de 4 GB, ejecutar en CPU o con descarga parcial.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), llama-cli -hf con descarga directa, Ollama, LM Studio, Jan, KoboldCpp, Open WebUI, llama-swap.
- Latencia y throughput estimados: no disponibles; la model card recomienda Flash Attention (-fa auto) y descarga total (-ngl 99) para maximizar rendimiento.
- Repositorio total: 10,9 GB; descargar solo el fichero GGUF deseado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| WizardLM-7B-Uncensored-i1-GGUF (este) | ~6,74B | 2.048 | other | GGUF (IQ*) | Cuantizacion iMatrix de QuixiAI/WizardLM-7B-Uncensored |
| QuixiAI/WizardLM-7B-Uncensored | ~6,74B | 2.048 | other | safetensors/PyTorch | Modelo base sin cuantizar |
| ggufvault/WizardLM-7B-Uncensored-GGUF | ~6,74B | 2.048 | other | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Mismo base, cuantizacion K-quants estandar |
| Modelos instruct Llama-2-7B (referencia) | ~7B | 4.096 | Llama 2 | GGUF/safetensors | Contexto mayor, pero con filtros eticos |

## Limitaciones y advertencias

- Ventana de contexto de solo 2.048 tokens: insuficiente para documentos largos, RAG con muchos fragmentos o conversaciones extensas.
- El ajuste "uncensored" elimina los filtros de rechazo, por lo que puede producir contenido no apropiado; requiere supervision y politicas de uso claras en produccion.
- Riesgo de alucinacion tipico de modelos 7B: no dispone de mecanismos de citacion ni de verificacion de hechos.
- No hay informacion sobre idiomas soportados; el entrenamiento en alpaca evol se asocia habitualmente al ingles, lo que limita su calidad en castellano.
- Licencia "other": hay que revisar los terminos de QuixiAI/WizardLM-7B-Uncensored antes de uso comercial.
- Calidad degradada en cuantizaciones agresivas (IQ3_M) respecto a las de 4 bits; para produccion, preferir IQ4_XS o IQ4_NL.
- No confirmado soporte nativo de tool calling ni comportamiento de agente; no recomendable para flujos automatizados que dependan de function calling estructurado sin evaluacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/QuixiAI/WizardLM-7B-Uncensored
- Variante K-quants estandar: https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Descarga IQ4_XS: https://huggingface.co/ggufvault/WizardLM-7B-Uncensored-i1-GGUF/resolve/main/WizardLM-7B-Uncensored.i1-IQ4_XS.gguf
- Dataset de entrenamiento: https://huggingface.co/datasets/ehartford/WizardLM_alpaca_evol_instruct_70k_unfiltered
- llama.cpp: https://github.com/ggml-org/llama.cpp
