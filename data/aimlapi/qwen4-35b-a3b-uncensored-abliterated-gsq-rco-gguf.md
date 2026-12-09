# aimlapi/Qwen4-35B-A3B-Uncensored-Abliterated-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Abliterated-GSQ-RCO-GGUF es una cuantización GGUF para llama.cpp del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts con 35 mil millones de parámetros totales y 3 mil millones activos por token. Sobre los pesos originales de Qwen se ha aplicado el adaptador de eliminación de rechazos Uncensored 1.8 del equipo Atomic Chat, que suprime el comportamiento de negativa del modelo base. El resultado lo publica aimlapi (AI/ML API), que además lo sirve en su propia infraestructura con 262K de contexto, razonamiento y tool calling.

La innovación técnica del repo es la aplicación del método GSQ-RCO del ISTA-DASLab, que asigna bits por tensor en lugar de usar una disposición fija. El fichero IQ3_S recomendado baja de 31,09 GB a 28,13 GB y genera un 5 % más rápido en una H100 (7,7 % con MTP) manteniendo MMLU dentro del ruido estadístico (145 frente a 142 de 200). El coste es una deriva respecto al Qwen original: la coincidencia top-1 cae del 86,66 % al 83,97 % y la KL sube de 0,141 a 0,206.

El modelo es relevante para quien necesite un MoE grande con contexto muy largo ejecutable en llama.cpp sobre hardware de 24-40 GB de VRAM, sin las restricciones de contenido del modelo original. La licencia es Apache 2.0. El repo ocupa 255,1 GB e incluye múltiples cuantizaciones desde IQ1_S hasta IQ3_S, con y sin la variante experimental GSQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), cuantizado a GGUF para llama.cpp |
| Parametros totales | 56.376.690.560 (según safetensors del modelo base); 35B nominales, 3B activos |
| Parametros activos | 3B por token |
| Longitud de contexto | 262K (según la API de aimlapi); no confirmado en la model card para uso local |
| Tipos de cuantizacion | IQ1_S, IQ2_S, IQ3_XXS, IQ3_S, Q2_K_XL; variantes RCO-layout-control y GSQ-head-pilot |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B de parámetros totales y 3B activos por token, lo que reduce el coste computacional de inferencia frente a un denso del mismo tamaño. Sobre esa base, Atomic Chat aplica su adaptador Uncensored 1.8, que elimina el comportamiento de rechazo; aimlapi fusiona el adaptador en los pesos y cuantiza con el método GSQ-RCO del ISTA-DASLab, que asigna bits por tensor en lugar de una disposición uniforme.

El repo incluye dos variantes de cuantización: RCO (asignación de bits por tensor, la recomendada) y GSQ (re-redondeo experimental de 3.317 filas de la capa de salida). Según la model card, GSQ no aporta mejoras: mismo MMLU, KL ligeramente superior y menor velocidad que RCO. Todos los ficheros incorporan la tabla n-gram IQ4_NL y la cabeza MTP (multi-token prediction) para decodificación especulativa. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto conversacional en formato GGUF para llama.cpp.
- Razonamiento y modo thinking (etiquetas think) según la model card de la API.
- Tool calling y function calling, indicado en la descripción del endpoint servido.
- Contexto largo de hasta 262K tokens (según la API; no confirmado para uso local).
- Decodificación especulativa mediante cabeza MTP integrada en todos los ficheros.
- Comportamiento sin rechazos (uncensored/abliterated) sobre el modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional de contexto largo: con hasta 262K tokens de ventana, puede mantener conversaciones multi-turno sobre documentos extensos o historiales completos sin truncar.
- Generación de código en pipelines locales: el soporte de tool calling permite integrarlo en flujos de CI/CD o agentes de edición de código ejecutados en llama.cpp sobre GPUs de 24-40 GB.
- Análisis de documentación técnica extensa: la combinación de MoE con 3B activos y contexto largo permite procesar manuales o bases de código grandes con coste de cómputo reducido por token.
- Despliegue en hardware de gama alta de consumo: el fichero IQ3_S de 28,13 GB cabe en una RTX 4090 de 24 GB solo con offload parcial, y en A100 40 GB o H100 de forma holgada.
- Investigación sobre alineación y rechazos: la variante abliterated permite estudiar el comportamiento del modelo sin las negativas del original, útil para evaluación de sesgos y robustez.
- Prototipado de agentes multi-paso: la cabeza MTP acelera la decodificación (hasta 136,4 tok/s en H100 con MTP activo), lo que reduce la latencia en bucles de razonamiento encadenado.
- Servicio de API sin censura: aimlapi lo ofrece como endpoint compatible con 262K de contexto a 0,12 USD por millón de tokens de entrada y 0,90 USD por millón de salida (gratuito hasta el 10 de diciembre de 2026).

## Benchmarks y rendimiento

Datos de la model card, medidos sobre 200 preguntas de MMLU (el azar acierta unas 50 de 200). La velocidad se mide en tokens de decodificación por segundo.

| Fichero | Tamano | MMLU / 200 | MTP off | MTP on | Hardware |
|---|---:|---:|---:|---:|---|
| Uncensored 1.8 stock (release previo) | 31,09 GB | 142 | 123,9 | 126,6 | H100 PCIe 80 GB |
| IQ3_S RCO layout (recomendado) | 28,13 GB | 145 | 130,1 | 136,4 | H100 PCIe 80 GB |
| IQ3_S GSQ head pilot | 28,13 GB | 145 | 125,8 | 135,1 | H100 PCIe 80 GB |
| IQ2_S rco | 24,91 GB | 145 | 108,0 | 116,2 | A100 SXM4 40 GB |
| IQ3_XXS rco | 27,06 GB | 136 | 106,0 | 121,7 | A100 SXM4 40 GB |
| Q2_K_XL rco | 25,98 GB | 142 | 106,8 | 121,5 | A100 SXM4 40 GB |
| IQ1_S rco | 21,48 GB | 99 | 113,0 | 116,9 | A100 SXM4 40 GB |

Métricas de fidelidad respecto al Qwen original: top-1 token match del 83,97 % (frente al 86,66 % del stock) y KL de 0,206 (frente a 0,141). El IQ3_XXS es el fichero pequeño con menor KL (0,24115) y el IQ1_S el peor (0,94056).

## Requisitos de hardware

- VRAM estimada: IQ1_S ~21,5 GB; IQ2_S ~25 GB; Q2_K_XL ~26 GB; IQ3_XXS ~27 GB; IQ3_S ~28,1 GB (más overhead de contexto KV).
- GPU recomendadas: H100 PCIe 80 GB y A100 SXM4 40 GB son las usadas en las mediciones del autor; una RTX 4090 de 24 GB solo admite IQ1_S completo o ficheros mayores con offload parcial a RAM.
- Cabe en consumer GPU: solo las cuantizaciones más agresivas (IQ1_S, IQ2_S) en GPUs de 24 GB; el resto requiere 32-48 GB o offload.
- Despliegue: llama.cpp es el runtime de referencia; compatible con Ollama y otros frontends que consuman GGUF. vLLM y TGI no se mencionan en la información disponible.
- Throughput medido: 130,1 tok/s (MTP off) y 136,4 tok/s (MTP on) para IQ3_S RCO en H100; 106-124 tok/s en A100 40 GB según fichero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU (200) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (IQ3_S RCO) | 35B MoE / 3B activos | 262K (API) | 145 | Apache 2.0 | GGUF en HF + API |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (stock) | 35B MoE / 3B activos | no disponible | 142 | Apache 2.0 | GGUF en HF |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B MoE / 3B activos | no disponible | no disponible | Apache 2.0 | GGUF en HF |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE / 3B activos | no disponible | no disponible | Apache 2.0 | safetensors en HF |

## Limitaciones y advertencias

- La eliminación de rechazos (abliteration) puede degradar la calidad en tareas que dependen de juicio ético o de seguridad; no se han publicado evaluaciones de seguridad del adaptador.
- Deriva respecto al modelo original: top-1 del 83,97 % y KL de 0,206, lo que implica divergencias medibles en la generación frente a Qwen4-35B-A3B.
- Las cuantizaciones bajas pierden calidad de forma acusada: IQ1_S cae a 99/200 en MMLU, cerca del azar (50/200).
- El contexto de 262K solo está confirmado en la API de aimlapi; en llama.cpp local depende de la configuración de KV cache y de la VRAM disponible.
- Idiomas soportados no documentados; el comportamiento multilingüe puede diferir del modelo base.
- La variante GSQ es experimental y no aporta mejoras según el propio autor; se recomienda usar los ficheros RCO.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sin rechazos puede incumplir políticas de plataformas o normativas sectoriales; la responsabilidad recae en el desplegador.
- Repo de 255,1 GB: la descarga completa es costosa; conviene bajar solo el fichero necesario.

## Enlaces

- Repo Hugging Face: https://huggingface.co/aimlapi/Qwen4-35B-A3B-Uncensored-Abliterated-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización GSQ-RCO del ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- GGUF stock de Atomic Chat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Paper RCO: https://arxiv.org/abs/2605.00649
- Paper GSQ: https://arxiv.org/abs/2604.18556
- API de aimlapi: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Documentación de aimlapi: https://docs.aimlapi.com
- Discord: https://discord.gg/pnv9K7D3Dg
- X (Twitter): https://x.com/aimlapi
