# ggufvault/Huihui-Qwen3-8B-abliterated-v2-GGUF

## Resumen

Huihui-Qwen3-8B-abliterated-v2-GGUF es la version cuantizada en formato GGUF del modelo Huihui-Qwen3-8B-abliterated-v2, una variante "abliterated" (sin las direcciones de rechazo eliminadas mediante tecnicas de abliteration) del Qwen3-8B de Alibaba. El modelo ha sido convertido y cuantizado por ggufvault mediante llama.cpp, ofreciendo pesos listos para ejecutar en entornos locales como Ollama, llama.cpp, LM Studio, Jan o Open WebUI.

Con 8.190.735.360 parametros y una ventana de contexto de 40.960 tokens, este modelo se posiciona como una opcion practica para despliegue local en GPU de consumo. La cuantizacion estatica K-Quant (Q8_0 y Q6_K) permite reducir el peso del modelo a 8,71 GB y 7,03 GB respectivamente, manteniendo una calidad muy cercana al modelo original en BF16.

La relevancia actual radica en la combinacion de un modelo de la familia Qwen3 —conocida por su buen rendimiento en razonamiento y codigo— con la eliminacion de los filtros de rechazo (abliteration), lo que lo hace util para aplicaciones que requieren respuestas sin restricciones tematicas, aunque con las advertencias eticas y de seguridad que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 8.190.735.360 (8,19B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K (K-Quant estatico); IQ4_NL, IQ4_XS, IQ3_M en repositorio separado i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-8B, un transformer decoder-only de la familia Qwen3 de Alibaba, con 8,19 mil millones de parametros. La variante Huihui-Qwen3-8B-abliterated-v2 ha sido modificada por huihui-ai mediante tecnicas de abliteration, que consisten en identificar y eliminar las direcciones en el espacio de activaciones responsables de los comportamientos de rechazo, sin necesidad de reentrenamiento completo.

La cuantizacion GGUF ha sido realizada por ggufvault mediante conversion estatica K-Quant con llama.cpp. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. El prompt format utiliza ChatML con etiquetas `<|im_start|>` y `<|im_end|>`, y soporta tool calling mediante etiquetas `<tool_call>`.

## Capacidades

- Generacion de texto conversacional en formato chat multi-turno.
- Razonamiento y resolucion de problemas, heredado de la familia Qwen3.
- Generacion de codigo y matematicas (capacidades tipicas de Qwen3-8B).
- Soporte de tool calling / function calling mediante formato ChatML con etiquetas `<tool_call>`.
- Capacidades de agentes y razonamiento multi-paso (segun el modelo base Qwen3).
- Comportamiento "uncensored" / abliterated: eliminacion de rechazos en temas sensibles.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se menciona soporte de vision ni audio en la informacion disponible.

## Casos de uso

- **Generacion de codigo en local**: el modelo puede ejecutarse en GPU de consumo con cuantizacion Q6_K (7,03 GB) y utilizarse como asistente de programacion en entornos sin conexion, gracias a su herencia de Qwen3-8B y su ventana de 40K tokens para incluir archivos de codigo completos en el contexto.
- **Chat conversacional sin filtros**: adecuado para aplicaciones de investigacion o creacion de contenido donde se requieren respuestas sin rechazos tematicos, aprovechando la abliteration del modelo.
- **Integracion en pipelines de agentes**: el soporte de tool calling mediante ChatML permite integrar el modelo en flujos de agentes que invocan funciones externas, con despliegue via llama-server con `--jinja` para tool calling nativo.
- **Atencion al cliente automatizada**: la ventana de 40.960 tokens permite gestionar conversaciones multi-turno con contexto largo, aunque la abliteration puede ser contraproducente en entornos donde se requiere moderacion estricta.
- **Prototipado rapido en LM Studio / Ollama**: el formato GGUF y las configuraciones one-click (Modelfile, llama-swap) permiten desplegar el modelo en minutos para pruebas de concepto locales.
- **Analisis de documentos extensos**: con 40K tokens de contexto, el modelo puede procesar documentos largos y responder preguntas sobre ellos en local, sin enviar datos a servicios en la nube.
- **Investigacion sobre seguridad en IA**: el modelo sirve como caso de estudio para evaluar el impacto de la abliteration en el rendimiento y la seguridad de los LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**:
  - Q8_0 (8,71 GB): ~10,6 GB minimos de RAM/VRAM.
  - Q6_K (7,03 GB): ~8,5 GB minimos de RAM/VRAM.
- **GPU recomendadas**: no se especifican modelos concretos en la informacion, pero por tamano de VRAM son adecuadas GPU con 12 GB o mas (RTX 3060 12GB, RTX 4070, RTX 4080, RTX 4090, A100, H100).
- **Cabe en consumer GPU**: si, en GPU con 12 GB o mas de VRAM para Q6_K; Q8_0 requiere ~11 GB, por lo que cabe en RTX 4080/4090 y en GPUs de 12 GB con margen ajustado.
- **Opciones de despliegue**: Ollama, llama.cpp (CLI y servidor OpenAI-compatible), LM Studio, Jan, KoboldCpp, Open WebUI, llama-swap.
- **Latencia y throughput estimados**: no disponibles en la informacion proporcionada.
- **Flags recomendados**: `-ngl 99` para offload completo a GPU, `-c 16384` o `-c 32768` para contexto, `--jinja` para tool calling nativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3-8B-abliterated-v2-GGUF | 8,19B | 40.960 | apache-2.0 | GGUF (Q8_0, Q6_K) | Abliterated, cuantizado por ggufvault |
| Qwen/Qwen3-8B | 8,19B | 40.960 | apache-2.0 | safetensors | Modelo base original, con filtros de seguridad |
| huihui-ai/Huihui-Qwen3-8B-abliterated-v2 | 8,19B | 40.960 | apache-2.0 | safetensors | Modelo base abliterated sin cuantizar |
| ggufvault/Huihui-Qwen3-8B-abliterated-v2-i1-GGUF | 8,19B | 40.960 | apache-2.0 | GGUF (iQuants) | Variante con cuantizacion iMatrix (IQ4_NL, IQ4_XS, IQ3_M) |

## Limitaciones y advertencias

- **Sesgos conocidos**: la abliteration elimina los mecanismos de rechazo, lo que puede aumentar la probabilidad de generar contenido sesgado, ofensivo o inseguro. No se han documentado evaluaciones de sesgo en la informacion disponible.
- **Riesgo de alucinacion**: como todo LLM de 8B, existe riesgo de alucinacion, especialmente en tareas de conocimiento factual. La cuantizacion Q6_K/Q8_0 mitiga la perdida de calidad, pero no elimina el riesgo.
- **Limitaciones de contexto o idioma**: el contexto maximo es de 40.960 tokens; los idiomas soportados no estan documentados en la informacion disponible.
- **Restricciones de licencia**: licencia apache-2.0, que permite uso comercial con atribucion. Sin embargo, el uso de un modelo abliterated en produccion puede conllevar riesgos legales y reputacionales segun la jurisdiccion y el caso de uso.
- **Caveats para produccion**: no se recomienda su uso en aplicaciones orientadas al publico sin moderacion adicional; la abliteration puede degradar el rendimiento en tareas que requieren seguir instrucciones de seguridad. No hay datos de benchmarks que confirmen el rendimiento tras la abliteration y cuantizacion.
- **Dependencia del modelo base**: el rendimiento final depende del modelo Huihui-Qwen3-8B-abliterated-v2, cuyas metricas no estan disponibles en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Huihui-Qwen3-8B-abliterated-v2-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3-8B-abliterated-v2
- Modelo upstream: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio i1-GGUF: https://huggingface.co/ggufvault/Huihui-Qwen3-8B-abliterated-v2-i1-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/ggufvault
