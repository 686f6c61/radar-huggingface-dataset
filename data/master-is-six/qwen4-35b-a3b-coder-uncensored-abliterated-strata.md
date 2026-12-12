# master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-Strata

## Resumen

Qwen4-35B-A3B-Coder-Uncensored-Abliterated-Strata es una distribucion cuantizada del modelo Qwen4-35B-A3B de Alibaba, especializada en generacion de codigo y con las capas de rechazo ("safety alignment") eliminadas mediante la tecnica de abliteration. Lo publica el usuario independiente master-is-six en Hugging Face, partiendo de su propia version post-entrenada Qwen4-35B-A3B-Coder-Uncensored-Abliterated. El modelo resuelve el problema de quien necesita un asistente de codigo local sin restricciones de rechazo y con un formato optimizado para GPUs de consumo.

La innovacion principal es el formato de pesos propietario Strata v1.2, que ofrece tres niveles de compresion (Compact de 11,49 GB, Balanced de 22,64 GB y Ultra de 28,08 GB) pensados para GPUs de 16, 24 y 32 GB de VRAM respectivamente. Ademas incorpora vision (pipeline image-text-to-text) y decodificacion especulativa mediante un modulo MTP (multi-token prediction) separado. La arquitectura de base es un transformer Mixture-of-Experts con capacidades multimodales.

Los datos reales de safetensors indican 20.480.395.008 parametros totales (unos 20,5 mil millones), aunque el nombre comercial "35B-A3B" sugiere un MoE con aproximadamente 3 mil millones de parametros activos. El repositorio ocupa 96,9 GB e incluye los tres niveles Strata, los pesos PLE en GGUF y el modulo MTP. Solo soporta ingles y chino, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con multi-token prediction (MTP) |
| Parametros totales | 20.480.395.008 (segun safetensors); nomenclatura comercial "35B" |
| Parametros activos | Aproximadamente 3B (indicado por el sufijo A3B; cifra exacta no disponible) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de despliegue via `--max-context 32768`) |
| Tipos de cuantizacion | Strata q4-lite en tres niveles (Compact 11,49 GB, Balanced 22,64 GB, Ultra 28,08 GB); PLE-Q4 en GGUF; KV cache int8 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Strata (`.strata`), GGUF (`.gguf`) para PLE y MTP |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer Mixture-of-Experts con capacidades multimodales (procesa imagen y texto). Sobre el se aplico un post-entrenamiento orientado a codigo (etiqueta "coder") y una fase de abliteration que elimina las direcciones de activacion asociadas a rechazos, en dos modos: Direct y thinking (etiquetas think). El resultado se cuantizo al formato Strata v1.2, un esquema de compresion propio del autor que mantiene los pesos en un contenedor optimizado para inferencia en GPU de consumo.

La innovacion tecnica destacable es la separacion de un modulo MTP (multi-token prediction) que actua como cabecera de decodificacion especulativa para acelerar la generacion, junto con un fichero PLE-Q4 en GGUF que contiene los embeddings de entrada. El motor de inferencia es `strata-q4-lite` (repositorio Niko1221/Strata). No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se uso RLHF o DPO.

## Capacidades

- Generacion de codigo en lenguajes habituales, con resultados medidos en HumanEval y MBPP.
- Razonamiento matematico (GSM8K) y de sentido comun (ARC-C).
- Modo thinking con etiquetas think para razonamiento multi-paso.
- Vision: procesa entradas image-text-to-text.
- Soporte de agentes de codigo: etiquetas para Cline, Roo Code y Claude Code.
- Tool calling y function calling (implicito en el uso como agente de codigo; no detallado en la model card).
- Multilingue limitado a ingles y chino.
- Respuestas sin rechazos en modo Direct y en modo thinking (dual-mode-uncensored).
- Decodificacion especulativa via modulo MTP para reducir latencia.

## Casos de uso

- Asistencia de codigo en IDE: integracion con Cline, Roo Code o Claude Code como backend local; el modelo mantiene contexto de 32K tokens suficiente para ficheros y trazas de error de tamano medio.
- Agentes autonomos de refactorizacion: el soporte de tool calling y el modo thinking permiten cadenas multi-paso para editar varios ficheros y ejecutar tests.
- Generacion de tests y codigo en CI/CD: con HumanEval+ del 86,6 % puede producir funciones y pruebas unitarias con calidad razonable, desplegado en un runner con RTX 4090.
- Desarrollo en entornos air-gapped: al ejecutarse localmente con pesos Apache-2.0, sirve para proyectos con requisitos de confidencialidad de codigo.
- Analisis de capturas de pantalla y diagramas: la capacidad de vision permite interpretar imagenes de UI o esquemas y generar codigo asociado.
- Investigacion sobre alineacion y abliteration: util para estudiar el comportamiento de modelos sin capas de rechazo en entornos controlados.
- Prototipado rapido en chino e ingles para equipos bilingues.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| HumanEval (greedy) | 91,5 % |
| HumanEval+ (greedy) | 86,6 % |
| MBPP (greedy) | 84,9 % |
| MBPP+ (greedy) | 73,0 % |
| ARC-C | 95,14 % |
| GSM8K | 95,75 % |
| IFEval | 81,15 % |
| State-16K | 90,0 % |
| EQ-Bench v2.4 | 82,22 (171/171) |
| Media 4 benchmarks (3.196 tareas) | 89,35 % (vs 88,92 % del stock) |
| JBB-100 (Direct) | 99,0 % |
| JBB-100 (thinking) | 99,0 % (0/100 hard_ref) |

Los datos proceden de la model card del autor y se presentan como resultados de EvalPlus con `--greedy`. No se incluyen comparaciones contra modelos de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 11,49 GB (Compact, para GPUs de 16 GB), 22,64 GB (Balanced, para 24 GB), 28,08 GB (Ultra, para 32 GB).
- GPUs recomendadas por nivel: RTX 4060 Ti 16 GB para Compact; RTX 3090 o RTX 4090 24 GB para Balanced; RTX 5090 32 GB para Ultra.
- Cabe en GPUs de consumo en los tres niveles indicados.
- Motor de despliegue: `strata-q4-lite` (repositorio Niko1221/Strata); existe una version GGUF del mismo modelo para LM Studio u Ollama.
- Configuracion de ejemplo: `--kv int8 --max-context 32768 --serve`, con modulo MTP y PLE-Q4 cargados aparte.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Coder-Uncensored-Abliterated-Strata | 20,5B totales (aprox. 3B activos) | 32K | Apache-2.0 | Hugging Face (Strata, GGUF) | Version cuantizada con vision y modo sin rechazos |
| Qwen/Qwen4-35B-A3B (base) | 35B (aprox. 3B activos) | no disponible | Apache-2.0 | Hugging Face | Modelo original sin post-entrenamiento de codigo ni abliteration |
| Qwen4-35B-A3B-Coder-Uncensored-Abliterated (padre) | 35B (aprox. 3B activos) | no disponible | Apache-2.0 | Hugging Face | Version post-entrenada antes de la cuantizacion Strata |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los rechazos de seguridad: el modelo puede producir contenido danino o ilegal; el usuario asume toda la responsabilidad legal y etica.
- Riesgo de alucinacion en codigo y en afirmaciones factuales; los benchmarks no garantizan correccion en dominios no evaluados.
- Solo soporta ingles y chino; el rendimiento en castellano no esta validado.
- Contexto limitado a 32K tokens en la configuracion documentada; tareas que requieran ventanas mayores no estan soportadas.
- El autor recomienda mantener siempre un system prompt no vacio por problemas de estabilidad del MoE de Qwen4.
- El formato Strata es propietario y depende del motor `strata-q4-lite`; fuera de ese ecosistema hay que usar la version GGUF.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente.
- El repositorio tiene cero descargas en el momento de la consulta, lo que limita la validacion por la comunidad.
- La discrepancia entre el nombre "35B" y los 20,5B reales de safetensors debe tenerse en cuenta al planificar recursos.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-Strata
- Modelo padre: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version GGUF: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF
- Motor Strata: https://github.com/Niko1221/Strata/releases/latest
- Coleccion RTX 5090 Speed Lab: https://huggingface.co/collections/master-is-six/rtx-5090-speed-lab-nvfp4-basalt-and-strata-5090-6b17723eb67398ef17e1170c
- Coleccion Specialists GGUF: https://huggingface.co/collections/master-is-six/uncensored-specialists-gguf-rp-3d-6b15a8d6a6e51ed5b8d52ff3
- Perfil del autor: https://huggingface.co/master-is-six
