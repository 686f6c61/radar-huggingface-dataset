# Experimentlab/Vidhi-AI-Instruct

## Resumen
Vidhi AI Instruct (Vidhi AI 7B) es un modelo de generacion de texto especializado en derecho indio, desarrollado por ExperimentLab y publicado en Hugging Face bajo su propia licencia comercial (ExperimentLab Commercial EULA). Se construye como un fine-tuning del modelo base Qwen2.5-7B-Instruct de 7.000 millones de parametros, orientado a jurisprudencia india y a los nuevos codigos penales y procesales de 2023: Bharatiya Nyaya Sanhita (BNS), Bharatiya Nagarik Suraksha Sanhita (BNSS) y Bharatiya Sakshya Adhiniyam (BSA).

El modelo aborda el problema de la brecha tecnologica en el sistema legal indio, pais con aproximadamente 50 millones de casos pendientes segun la propia model card, y se plantea como una solucion "soberana" que puede ejecutarse completamente offline en GPU locales o CPU de borde para evitar fugas de datos de clientes. Su propuesta de valor es combinar conocimiento estatutario indio con capacidades conversacionales en ingles e hindi, incluyendo citas de secciones concretas.

Es relevante ahora porque representa un ejemplo de modelo vertical de dominio muy acotado (legal indio) construido por un solo autor fundador sobre un modelo abierto, con enfoque en cumplimiento normativo, ejecucion air-gapped y una licencia comercial restrictiva que separa el uso academico gratuito del uso empresarial de pago. El tamano del repositorio figura como 0.0 GB en la informacion disponible, es decir, los pesos podrian no estar publicados o no estar indexados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, heredada de Qwen2.5-7B-Instruct (detalles internos no disponibles en la model card) |
| Parametros totales | 7B (segun nombre del modelo y modelo base Qwen2.5-7B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base Qwen2.5-7B-Instruct soporta ventanas largas, pero no se especifica valor para este fine-tuning) |
| Tipos de cuantizacion | No disponible oficialmente; el autor menciona cuantizacion GGUF y QLoRA en su oferta de servicios, pero no se publican artefactos |
| Idiomas soportados | Ingles (en) e hindi (hi) |
| Licencia | ExperimentLab Commercial Enterprise EULA (licencia "other"); uso academico/personal gratuito, uso comercial requiere licencia de pago |
| Formato de pesos | Safetensors (etiqueta del repo); no se confirma disponibilidad real de pesos (tamano 0.0 GB) |

## Arquitectura y entrenamiento
La arquitectura subyacente corresponde a un transformer decoder-only de tipo Qwen2.5-7B-Instruct, con 7.000 millones de parametros. El fine-tuning se realizo con tecnicas de adaptacion de bajo rango: QLoRA en 4 bits NormalFloat (NF4) con rango r=64, alpha=128 y 7 proyecciones objetivo, empleando las librerias Unsloth y TRL. El autor indica que el entrenamiento se llevo a cabo en dos GPU Tesla T4 alquiladas en Kaggle, lo que sugiere un presupuesto de computo modesto y un dataset de adaptacion de dominio relativamente compacto.

No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del corpus (aunque se habla de 1.000 preguntas estatutarias no vistas en evaluacion y de un "corpus curado"), ni si se aplicaron fases de RLHF, DPO o entrenamiento continuado adicionales. La especializacion se centra en tres cuerpos normativos indios de 2023 (BNS, BNSS, BSA) mas legislacion fiscal y mercantil (GST Act, SARFAESI, Negotiable Instruments Act). El autor tambien menciona un modulo de RAG que recupera clausulas estatutarias exactas antes de generar respuestas en el demo de Colab con interfaz Chainlit, aunque no se especifica si ese RAG forma parte del modelo o se gestiona externamente.

## Capacidades
- Generacion de texto conversacional en ingles e hindi, con foco en terminologia juridica india.
- Mapeo entre secciones del Codigo Penal indio (IPC) y la nueva Bharatiya Nyaya Sanhita (BNS) 2023, por ejemplo IPC 302 / 420 / 376 frente a las nuevas secciones equivalentes.
- Razonamiento sobre procedimiento penal segun BNSS 2023: fianza en juicio (seccion 479), Zero FIR (seccion 173), umbrales estatutarios.
- Recuerdo de precedentes constitucionales y jurisprudencia del Tribunal Supremo de India.
- Razonamiento estatutario sobre materias fiscales y mercantiles: GST (seccion 16(2) sobre IVA soportado), SARFAESI, seccion 138 de la Negotiable Instruments Act (aviso a 30 dias y ventana de subsanacion de 15 dias).
- Capacidades multilingues limitadas a en/hi (no consta soporte de otros idiomas).
- No consta soporte explicito de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.
- Modo "thinking" o etiquetas think: no mencionado en la model card.

## Casos de uso
- Asesoria juridica preliminar en despachos indios: el modelo puede explicar secciones concretas de BNS 2023, BNSS 2023 y BSA 2023 en ingles o hindi, con citas de seccion, reduciendo el tiempo de consulta manual del letrado. Es adecuado porque el fine-tuning se ha orientado especificamente a esos cuerpos normativos.
- Atencion al ciudadano en juzgados y talukas: un asistente local podria responder preguntas sobre requisitos de fianza, procedimiento de FIR o umbrales legales sin conexion a Internet, encajando con el objetivo del autor de despliegue air-gapped en zonas sin infraestructura.
- Traduccion y explicacion de conceptos legales ingles-hindi: dado el soporte bilingue del modelo, se puede emplear para generar resumenes o explicaciones de procedimientos judiciales en hindi para usuarios no angloparlantes.
- Analisis preliminar de contratos mercantiles indios: el modelo conoce la Negotiable Instruments Act, GST y SARFAESI, por lo que puede asistir en la redaccion de avisos legales (por ejemplo, el aviso a 30 dias de la seccion 138) o en la identificacion de requisitos fiscales.
- Soporte a estudiantes y oposiciones juridicas: la licencia permite uso academico y educativo gratuito, lo que facilita su uso en asignaturas de derecho indio, preparacion de examenes y estudios comparados IPC/BNS.
- Evaluacion de riesgos legales internos en empresas: un equipo legal puede integrar el modelo en entornos auditados offline para clasificar consultas internas y derivar las que requieran asesoramiento humano, siempre con licencia comercial en vigor.
- Generacion de borradores de opiniones legales con estructura estatutaria: el modelo puede producir esquemas de respuesta que citan secciones y precedentes, que despues se revisan manualmente; es util como primer borrador pero requiere verificacion humana por riesgo de alucinacion.

## Benchmarks y rendimiento
Los unicos datos publicados en la model card son los de la evaluacion propia del autor sobre 1.000 preguntas estatutarias no vistas. No se proporcionan resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparaciones externas independientes.

| Dimension evaluada | Base Qwen 2.5 7B | Vidhi AI 7B Instruct | Delta |
|---|---:|---:|---:|
| BNS 2023 Penal Section Mapping (vs IPC 302/420/376) | 32,4 % | 88,2 % | +55,8 % |
| BNSS Procedural Adjudication (Sec 479 Bail / Sec 173 Zero FIR) | 29,8 % | 85,6 % | +55,8 % |
| Indian Constitutional Precedent Recall | 51,0 % | 84,3 % | +33,3 % |
| Statutory Jurisprudence Reasoning (1K Curated Corpus) | 42,6 % | 87,9 % | +45,3 % |

Estos datos proceden de la model card oficial y no han sido reproducidos por terceros. La model card los describe como "Certified" pero no adjunta metodologia detallada de evaluacion, prompt template ni protocolo de scoring.

## Requisitos de hardware
- VRAM estimada para inferencia: al ser un modelo de 7B, entre 14 y 16 GB en precision 16 bits, entre 5 y 6 GB en cuantizacion 4-bit, y entre 8 y 10 GB en 8-bit (estimaciones tipicas para un 7B; no publicadas por el autor).
- GPU recomendadas: NVIDIA A100, H100, L40S o RTX 4090 para servir en produccion; Tesla T4 (16 GB) fue usado para el entrenamiento segun la model card, por lo que tambien es viable para inferencia en 4-bit.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 3080) usando cuantizacion 4-bit. No cabe holgadamente en tarjetas de 6 GB sin cuantizacion agresiva.
- Opciones de despliegue: el autor menciona ejecucion offline en GPU locales y CPU de borde; vLLM, llama.cpp y Ollama son opciones tecnicas habituales para modelos Qwen2.5-7B, aunque no se publican artefactos GGUF en el repositorio (tamano 0.0 GB) y el autor ofrece servicios de cuantizacion GGUF bajo encargo.
- Latencia y throughput: no disponible.
- Restriccion de despliegue importante: copyright (c) 2026 Shreyansh Singh / ExperimentLab, y el propio autor certifica que el entrenamiento se realizo en Kaggle Dual Tesla T4, lo que conlleva limitaciones del entorno gratuito.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vidhi AI 7B Instruct | 7B | No disponible | Derecho indio (BNS/BNSS/BSA, GST, SARFAESI) | ExperimentLab Commercial EULA (gratuita solo academica) | Repo HF con 0.0 GB y 0 descargas |
| Qwen2.5-7B-Instruct (modelo base) | 7B | Ventana larga (valor exacto no confirmado en esta ficha) | Generalista, multilingue (mas de 29 idiomas) | Apache 2.0 (por defecto en la familia Qwen2.5) | Ampliamente disponible |
| Modelos juridicos open source en ingles (por ejemplo, familia Legal-BERT o similares) | 100-500M tipicos en BERT legal | 512 tokens tipicos | Clasificacion y extraccion legal, no generacion | Apachi/Apache-like segun modelo | Disponible en HF |
| Llama 3.1 8B Instruct | 8B | 128K (oficial) | Generalista | Llama 3.1 Community License | Disponible en HF |

Frente a los generalistas, Vidhi AI 7B destaca por el conocimiento especifico de BNS 2023, BNSS 2023, BSA 2023 y normativa fiscal india, mientras que su licencia comercial restrictiva y su escasa validacion externa son sus principales desventajas frente a modelos abiertos ampliamente auditados.

## Limitaciones y advertencias
- Sesgos conocidos: no se han documentado evaluaciones de sesgo en la model card; al especializarse en derecho indio, puede presentar sesgos hacia interpretaciones particulares o hacia la jurisprudencia mas representada en los datos.
- Riesgo de alucinacion: alto en materia legal, como en cualquier LLM; el autor no publica tasas de alucinacion ni detalla el proceso de verificacion. Cualquier cita de seccion o sentencia debe verificarse con la fuente oficial.
- Contexto e idiomas: solo se soportan ingles e hindi; no consta soporte de otras lenguas indigenas de India (por ejemplo, tamil, bengali, marathi) que suponen una gran parte del sistema judicial en las talukas.
- Licencia restrictiva: el uso comercial, produccion, reventa cerrada o integracion empresarial requiere una licencia comercial de pago de ExperimentLab; el uso academico, educativo y personal es gratuito. La licencia es "other" y no es OSI-approved.
- Proteccion de datos y "soberania": el autor defiende el despliegue air-gapped, pero no se publica ninguna certificacion de seguridad ni auditoria independiente (el servicio Tarkbench Proof es una oferta comercial de auditoria, no una certificacion existente).
- Disponibilidad del modelo: el repositorio tiene 0 descargas, 0 likes y 0.0 GB de tamano, lo que sugiere que los pesos podrian no estar disponibles. Conviene descargar el modelo y comprobar la integridad antes de considerarlo en produccion.
- Oferta en la model card: el documento mezcla informacion tecnica con material promocional de servicios comerciales (Tarkbench Fit, Tarkbench Proof, fine-tuning bajo encargo). No debe tratarse como evidencia tecnica independiente.
- Hardware de entrenamiento muy modesto (dos Tesla T4) y dataset de evaluacion cerrado; sin protocolo de evaluacion detallado, los benchmarks publicados deben considerarse no verificados.
- Incompatibilidades: aunque el modelo base soporta tool calling y agentes, no se confirma que esas capacidades sobrevivan al fine-tuning ni que esten validadas en Vidhi AI.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Experimentlab/Vidhi-AI-Instruct
- Licencia (EULA): https://experimentlab.in/licensing
- Sitio del autor: https://experimentlab.in
- Demo interactivo en Google Colab (Chainlit): https://colab.research.google.com/gist/shreyansh001boy-tech/46a6c9e902e161ff947be68fc156e709/colab_demo_vidhi_7b.ipynb
- CLI tarkbench (GitHub): https://github.com/shreyansh001boy-tech/tarkbench
- Perfil GitHub del autor: https://github.com/shreyansh001boy-tech
- Dataset de evaluacion (HF): https://huggingface.co/datasets/Experimentlab/tarkbench-starter-eval
- Perfil HF del autor: https://huggingface.co/shreyansh12183
- Contacto comercial: support@experimentlab.in
- Contacto fundador: shreyansh@experimentlab.in
