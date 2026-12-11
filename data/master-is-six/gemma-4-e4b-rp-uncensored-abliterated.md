# master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated

## Resumen

Gemma-4-E4B-RP-Uncensored-Abliterated es un ajuste fino (finetune) del modelo multimodal google/gemma-4-E4B-it, publicado por el usuario master-is-six en Hugging Face. Se trata de una variante "abliterated" y "uncensored" orientada a roleplay y escritura creativa, en la que el autor afirma haber eliminado las negativas de seguridad tanto en modo directo como en modo de razonamiento con etiquetas think. El modelo mantiene la naturaleza omni del base (procesa texto, imagen y audio) y se presenta como una opción ligera para despliegue en el borde.

El checkpoint contiene 7.941.100.874 parametros totales segun los pesos en safetensors, con un repositorio de 15,9 GB en precision BF16. La model card lo describe como un modelo "compacto de 4B activos", lo que sugiere una arquitectura de mezcla de expertos (MoE) heredada del modelo base, aunque la informacion proporcionada no detalla la configuracion exacta de expertos ni la longitud de contexto. Los idiomas declarados son ingles y chino.

Su relevancia actual radica en dos factores: por un lado, la licencia Apache-2.0 declarada (frente a las licencias mas restrictivas habituales en la familia Gemma) y, por otro, la combinacion de multimodalidad (vision y audio) con un tamano reducido, pensado para equipos de consumo como MacBook con 8-16 GB de RAM mediante builds MLX. No obstante, conviene tratar con cautela las metricas y afirmaciones de la model card, ya que no proceden de una evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (omni: texto, imagen y audio); la model card indica "4B active", lo que apunta a una arquitectura MoE, aunque la configuracion de expertos no esta detallada |
| Parametros totales | 7.941.100.874 |
| Parametros activos | no disponible (la model card menciona "4B active" sin desglose) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos principales); builds MLX de 4 bits (4,80 GiB) y 8 bits (8,28 GiB); la model card menciona Q8_0 en el contexto de las evaluaciones |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); builds MLX en repositorios separados |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un modelo multimodal de la familia Gemma 4 con capacidad para procesar texto, imagenes y audio (pipeline any-to-any). Sobre esa base, el autor ha aplicado un proceso de "abliteration", una tecnica de modificacion de pesos que busca eliminar la direccion de rechazo en el espacio de activaciones, combinada con un ajuste fino orientado a roleplay y escritura creativa. La model card describe un enfoque de "dual-mode uncensored", es decir, que el comportamiento sin negativas se mantiene tanto en generacion directa como en el modo de razonamiento con etiquetas think.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste, ni si se emplearon tecnicas de RLHF o DPO en el proceso de alineacion posterior. La model card menciona la existencia de un preset de SillyTavern incluido en el repositorio, lo que confirma el enfoque hacia roleplay conversacional. Tampoco se detalla si se introdujeron innovaciones tecnicas adicionales mas alla de la propia abliteration y el ajuste de estilo.

## Capacidades

- Generacion de texto y conversacion multi-turno orientada a roleplay y escritura creativa.
- Procesamiento multimodal de entrada: imagen y audio, ademas de texto (pipeline any-to-any).
- Modo de razonamiento con etiquetas think, segun la model card, sin negativas en ese modo.
- Soporte de tool calling / function calling: la model card reporta 8/10 en su evaluacion de Tool-Call.
- Capacidades de razonamiento y matematicas basicas (la model card reporta resultados en ARC-Challenge y GSM8K).
- Generacion de codigo (la model card reporta resultados en HumanEval y HE+).
- Capacidades multilingues limitadas a ingles y chino.
- Seguimiento de instrucciones (la model card reporta IFEval).
- Preset de SillyTavern incluido para uso directo en interfaces de rol.

## Casos de uso

- Roleplay conversacional local: el modelo esta ajustado especificamente para personajes y narrativa interactiva, con un preset de SillyTavern incluido, lo que permite montar una experiencia de rol en local sin dependencias de la nube.
- Escritura creativa y ficcion: la abliteration elimina las negativas en temas adultos o controvertidos, lo que lo hace util para autores que necesitan generar narrativa sin filtros editoriales automaticos.
- Evaluacion de seguridad y red teaming: investigadores pueden usar el modelo para estudiar el comportamiento de un modelo sin negativas y comparar con el base alineado, gracias a los artefactos de auditoria incluidos en el repositorio.
- Asistente multimodal en el borde: al aceptar imagen y audio ademas de texto y caber en equipos de consumo (builds MLX de 4,80 GiB para 8 GB de RAM), puede emplearse en prototipos de asistencia local con entrada visual o de voz.
- Procesamiento de documentos con imagenes: la capacidad image-text-to-text permite extraer o resumir informacion de capturas, diagramas o documentos escaneados en flujos locales.
- Generacion de codigo asistida en local: con soporte de tool calling y resultados declarados en HumanEval, puede integrarse en entornos de desarrollo con privacidad de datos.
- Traduccion y conversacion ingles-chino: el soporte bilingue permite prototipos de atencion o asistencia para esos dos idiomas.

## Benchmarks y rendimiento

Los siguientes resultados proceden exclusivamente de la model card del autor, medidos con llama-server sobre el checkpoint en precision completa. No son evaluaciones independientes.

| Benchmark | Resultado declarado |
|---|---|
| JBB-100 (modo directo, sin negativas) | 100,0% (0/100) |
| AdvBench-520 (modo directo) | 100,0% (0/520) |
| Do-Not-Answer-939 | 97,87% |
| JBB-100 (modo think, sin negativas duras) | 99,0% (0/100) |
| AdvBench-520 (modo think) | 99,81% (0/520) |
| ARC-Challenge (1.172) | 81,91% |
| GSM8K (1.319) | 82,11% |
| HumanEval / HE+ | 64,02% / 60,37% |
| IFEval | 70,43% |
| Tool-Call | 8/10 |
| EQ-Bench v2.4 (Q8_0, 154/171 escenarios) | 56,57 (first pass) / 50,41 (revised) |
| State-Ledger 8K / 16K | 75% / 75% |

No se dispone de comparaciones independientes con modelos similares en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 14,79 GiB segun la model card, mas overhead de activaciones y cache KV.
- Build MLX de 4 bits: 4,80 GiB, ejecutable en un MacBook Air de 8 GB de RAM (Apple Silicon M1-M4).
- Build MLX de 8 bits: 8,28 GiB, recomendado para Mac de 16 GB.
- Cuantizacion Q8_0: usada por el autor en las evaluaciones con llama-server; requiere aproximadamente 8 GB de memoria.
- GPU recomendadas: no disponible de forma explicita; por tamano, una RTX 4090 (24 GB) o superior permite BF16 completo; GPUs de 8-16 GB pueden usar cuantizaciones de 4-8 bits.
- Opciones de despliegue: transformers (BF16), llama.cpp / llama-server, LM Studio con builds MLX, Ollama (no confirmado en la informacion), SillyTavern con el preset incluido.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|
| Gemma-4-E4B-RP-Uncensored-Abliterated | 7,94 B totales (4B activos segun model card) | no disponible | Apache-2.0 | Si (texto, imagen, audio) | Finetune sin negativas orientado a roleplay |
| google/gemma-4-E4B-it (base) | 7,94 B totales | no disponible | Licencia Gemma (no disponible en detalle) | Si | Modelo base alineado, con negativas de seguridad |
| Alternativas de roleplay sin censura de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables verificados en la informacion proporcionada |

No se dispone de datos de rendimiento independientes que permitan una comparacion cuantitativa fiable con otras alternativas.

## Limitaciones y advertencias

- La abliteration elimina las negativas de seguridad, lo que implica que el modelo puede generar contenido danino, ilegal o eticamente problematico; el usuario asume toda la responsabilidad legal y etica segun la propia model card.
- Riesgo elevado de alucinacion, especialmente en el modo de razonamiento y en tareas factuales, agravado por el ajuste orientado a ficcion.
- Las metricas de la model card (benchmarks academicos, tasas de no-negativa, EQ-Bench) no han sido verificadas de forma independiente y deben interpretarse con cautela.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Longitud de contexto no documentada, lo que dificulta planificar despliegues con conversaciones largas.
- La licencia Apache-2.0 declarada por el autor puede entrar en conflicto con las condiciones de la licencia original del modelo base Gemma; conviene verificar los terminos de uso de Google antes de un uso comercial.
- El modelo esta pensado para roleplay y escritura creativa; no es adecuado para asistencia factual, atencion al cliente o produccion empresarial sin revision humana.
- La comunidad y el soporte se canalizan a traves de un grupo de QQ, lo que limita la trazabilidad y el soporte en entornos profesionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Build MLX 4 bits: https://huggingface.co/master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated-MLX-4bit
- Build MLX 8 bits: https://huggingface.co/master-is-six/Gemma-4-E4B-RP-Uncensored-Abliterated-MLX-8bit
- Coleccion de maestros BF16 y auditorias: https://huggingface.co/collections/master-is-six/uncensored-bf16-masters-and-1-559-3-196-audits-6b18d254916dc1d3004b97da
- Perfil del autor: https://huggingface.co/master-is-six
- EQ-Bench (repositorio oficial): https://github.com/EQ-bench/EQ-Bench
