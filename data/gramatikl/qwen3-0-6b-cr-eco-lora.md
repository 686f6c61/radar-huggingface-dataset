# GramatikL/qwen3-0.6b-cr-eco-lora

## Resumen

`qwen3-0.6b-cr-eco-lora` es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3-0.6B, desarrollado por Jurgen Herrera Alfaro (UNA) a partir de la propuesta *Ecosystem Sandbox* de Diego Obando, en el contexto del hackathon CRBDS 2026 (CeNAT / CNCA). Su objetivo no es incorporar conocimiento factual nuevo, sino modificar el estilo de respuesta del modelo base: convertirlo en un asistente educativo en espanol, con tono divulgativo y enfoque en ecologia, biodiversidad, conservacion y clima de Costa Rica.

El adaptador se entrena con 190 conversaciones de un solo turno en espanol y solo 1 146 880 parametros entrenables (0,19 % del total). Esta pensado para usarse junto con una base de conocimiento RAG de documentos cientificos; el propio autor advierte que, sin recuperacion, el modelo sigue afirmando datos erroneos con seguridad.

Es relevante como ejemplo de adaptacion de bajo coste (entrenamiento en CPU, precision float32, rango LoRA 8) para dominios muy especificos y con recursos limitados, y como caso practico de los limites del fine-tuning frente a la recuperacion de conocimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-0.6B |
| Parametros totales | 597 M (modelo base) + 1 146 880 entrenables en el adaptador (0,19 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de secuencia maxima en entrenamiento; contexto del base segun Qwen3-0.6B (no confirmado en la informacion disponible) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Qwen3-0.6B) |
| Idiomas soportados | espanol |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA en subcarpeta `qwen3-0.6b-cr-eco-lora/`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 y alpha 16, con dropout 0,05, aplicado unicamente a las proyecciones `q_proj` y `v_proj` del transformer Qwen3-0.6B. El entrenamiento consistio en supervised fine-tuning con enmascaramiento de perdida (solo cuentan los tokens del asistente; las etiquetas del prompt se fijan a -100), 2 epocas (48 pasos), batch efectivo de 8 (2 x acumulacion de gradiente 4), learning rate 2e-4 con schedule coseno y warmup del 5 %, longitud maxima de 512 tokens y precision float32 sobre CPU.

Los datos son 190 conversaciones de un solo turno en espanol (formato `{"messages": [system, user, assistant]}`), con longitudes de 156 a 370 tokens (media 260) y sin truncamientos. Las fuentes incluyen documentos cientificos, material sobre biodiversidad y cambio climatico de Costa Rica y entrevistas con naturalistas y conservacionistas. Se reservaron 25 ejemplos como conjunto de validacion. La perdida de entrenamiento bajo de 2,56 (paso 5) a 2,25 (paso 45), un descenso modesto coherente con el tamano reducido del dataset y el bajo rango del adaptador. No se aplicaron RLHF ni DPO.

## Capacidades

- Generacion de texto educativo en espanol con tono divulgativo y enfoque en Costa Rica.
- Respuestas de formato corto orientadas a preguntas de un solo turno.
- Encuadre tematico en ecologia, biodiversidad, conservacion y clima.
- Integracion con pipelines RAG: el modelo cita fuentes cuando la evidencia se incluye en el prompt.
- Reconocimiento ocasional de limites de la evidencia (solo en configuracion con RAG).
- No soporta tool calling ni function calling de forma documentada.
- No soporta agentes ni razonamiento multi-paso.
- No soporta vision ni audio.
- Modo thinking desactivado: se entreno y debe usarse con `enable_thinking=False` en la plantilla de chat.

## Casos de uso

- Chatbot educativo del hackathon CRBDS 2026: el adaptador se usa en la aplicacion *Ecosystem Sandbox* junto a una base RAG de documentos cientificos, enviando la evidencia en el prompt con el formato `Evidencia cientifica: ... Pregunta: ...`.
- Divulgacion sobre biodiversidad costarricense en entornos escolares: respuestas breves y en lenguaje sencillo sobre ecosistemas como el bosque nuboso, adecuadas para materiales didacticos de nivel basico.
- Asistente de consulta con recuperacion documental: para preguntas factuales se recuperan fragmentos de documentos cientificos y se inyectan en el prompt, de modo que el modelo reformule la evidencia en espanol claro.
- Prototipado rapido de asistentes de dominio en hardware modesto: al ser un adaptador de 0,19 % de parametros sobre un base de 597 M, se puede desplegar en CPU o en GPUs de consumo para demos y pruebas de concepto.
- Generacion de borradores de fichas y resumenes de material de conservacion: el modelo produce texto divulgativo a partir de extractos proporcionados, que luego se revisan manualmente.
- Experimentacion academica sobre limites del fine-tuning: sirve como caso de estudio reproducible de como un LoRA de bajo rango cambia el estilo pero no garantiza correccion factual, util en cursos de IA y evaluacion de sistemas RAG.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La evaluacion del autor es cualitativa y compara tres configuraciones sobre las mismas preguntas del conjunto reservado:

| Criterio | Modelo base | Adaptador sin RAG | Adaptador con RAG |
|---|---|---|---|
| Idioma | Responde en ingles a preguntas en espanol | Espanol | Espanol |
| Tono | Enciclopedico, muy seguro | Corto, educativo, enfoque costarricense | Igual, con citas de fuentes |
| Hechos | Inventa datos (p. ej. una "*Rana goldfish*", "las islas de Costa Rica") | Vago y parcialmente erroneo (sitúa el sapo dorado en Costa Rica sin indicar que esta extinto) | Correcto cuando la evidencia cubre la pregunta (sapo dorado: Monteverde, unos 1500 m, endemico) |
| Reconoce falta de conocimiento | No | No | Solo a veces |

El autor indica que tiene previsto aplicar una rubrica de 0 a 6 (precision, reconocimiento de limites de la evidencia y claridad) sobre las preguntas reservadas, pero no hay puntuaciones cuantitativas publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 597 M parametros; en float32 ocupa aproximadamente 2,4 GB y en float16 unos 1,2 GB, mas el adaptador LoRA (unos 4,6 MB en float32). Cifras estimadas a partir del numero de parametros, no publicadas por el autor.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; el autor entreno y probo en CPU con float32.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en CPU para demos.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado por el autor); el adaptador puede fusionarse con el base para usarse con llama.cpp, Ollama o vLLM, aunque estas rutas no estan documentadas en la model card.
- Nota de carga: con PEFT 0.22, `PeftModel.from_pretrained(..., subfolder=...)` falla con "Can't find weights"; hay que descargar la subcarpeta `qwen3-0.6b-cr-eco-lora/` con `snapshot_download` y cargarla desde disco.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-0.6b-cr-eco-lora | 597 M base + 1,1 M adaptador | 512 tokens en entrenamiento | Ecologia de Costa Rica en espanol, via LoRA | apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen3-0.6B | 597 M | Contexto nativo de Qwen3-0.6B (no confirmado en la informacion disponible) | Modelo generalista multilingue | apache-2.0 | Hugging Face |
| Adaptadores LoRA de dominio equivalents | Variable | Variable | Ajuste de estilo sobre un base pequeno | Segun autor | No disponible |

No se dispone de datos de rendimiento comparativos publicados entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- El fine-tuning no anade conocimiento fiable: sin RAG, el modelo afirma datos erroneos con seguridad (por ejemplo, situa el sapo dorado en Costa Rica sin mencionar su extincion).
- Solo reconoce la falta de conocimiento de forma ocasional, incluso con RAG.
- Entrenado con solo 190 ejemplos y 48 pasos; la perdida bajo de 2,56 a 2,25, lo que indica un ajuste limitado.
- Entrenado para conversaciones de un solo turno; el comportamiento en dialogos multi-turno no esta evaluado.
- El formato de evidencia usado en la aplicacion (`Evidencia cientifica: ... Pregunta: ...`) nunca se vio durante el entrenamiento, lo que puede degradar el rendimiento en ese modo.
- Requiere mantener el system prompt exacto de entrenamiento y pasar `enable_thinking=False` a la plantilla de chat.
- Sin `<|im_end|>` como token de parada, el modelo puede generar hasta `max_new_tokens`.
- Idioma limitado al espanol; no hay evaluacion de sesgos ni de robustez.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias de correccion factual; en produccion es imprescindible validacion humana y recuperacion documental.
- Riesgo de alucinacion alto en preguntas factuales fuera del contexto recuperado.

## Enlaces

- Hugging Face: https://huggingface.co/GramatikL/qwen3-0.6b-cr-eco-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Contexto del hackathon: CRBDS 2026 (CeNAT / CNCA), sin URL disponible en la informacion proporcionada.
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
