# HaohanYuan01/ForgePrint-4B

## Resumen

ForgePrint-4B es un adaptador LoRA publicado por HaohanYuan01 sobre el modelo base google/gemma-3-4b-it, orientado a una tarea muy concreta: la atribucion de autoria y el analisis de procedencia (authorship attribution y provenance) de textos generados por IA. No es un modelo generalista de proposito multiple, sino un ajuste fino especializado que trata de identificar la huella estilistica o de origen de un texto, dentro del ambito de la seguridad en IA.

El modelo se distribuye unicamente como pesos de adaptador en formato safetensors mediante la libreria PEFT, con un tamano de repositorio de aproximadamente 0,7 GB, coherente con un adaptador LoRA sobre un transformer de 4B de parametros. Hereda del modelo base la arquitectura, la ventana de contexto y el tokenizador de Gemma 3 4B-IT, aunque la informacion disponible no detalla esos valores de forma explicita.

Su relevancia actual reside en el nicho: la trazabilidad de contenido sintetico es un problema creciente para plataformas, medios y equipos de cumplimiento. El acceso esta restringido (gated) en Hugging Face y requiere aceptar las condiciones de la licencia Gemma, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre google/gemma-3-4b-it (transformer decoder-only) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Gemma 3 4B-IT) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; la cuantizacion dependeria del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma (terminos de uso de Google) |
| Formato de pesos | Safetensors (adaptador LoRA, libreria PEFT) |

## Arquitectura y entrenamiento

ForgePrint-4B no es un modelo entrenado desde cero, sino un adaptador LoRA acoplado a google/gemma-3-4b-it. La arquitectura subyacente es la de Gemma 3 4B-IT: un transformer decoder-only con atencion por ventanas deslizantes y atencion global combinadas, disenado para instrucciones y conversacion. El adaptador modifica un subconjunto de pesos del modelo base para especializarlo en la tarea de atribucion de autoria y procedencia.

La informacion proporcionada no incluye detalles sobre el volumen de datos de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El tag de arXiv (arxiv:2609.38831) sugiere la existencia de un articulo asociado, pero su contenido no esta disponible en la informacion consultada. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio ajuste LoRA.

## Capacidades

- Analisis de atribucion de autoria: el modelo esta especializado en estimar que modelo o fuente genero un texto, o en identificar patrones de procedencia.
- Analisis de procedencia (provenance): orientado a tareas de trazabilidad de contenido sintetico.
- Generacion de texto y modo conversacional: hereda las capacidades del modelo base Gemma 3 4B-IT, aunque el ajuste puede degradar el rendimiento generalista.
- Soporte multilingue limitado: el modelo declara unicamente ingles (en), a pesar de que el base soporta mas idiomas.
- Tool calling / function calling: no documentado especificamente para el adaptador; el modelo base lo soporta, pero el ajuste no lo garantiza.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este adaptador.
- Capacidades especiales (vision, audio, thinking mode): no documentadas.

## Casos de uso

- Moderacion de contenido generado por IA: el modelo puede analizar textos sospechosos y aportar una senal de atribucion que ayude a plataformas a marcar contenido sintetico no declarado.
- Verificacion editorial: medios y agencias pueden usar el adaptador como filtro previo para detectar articulos o resenas con alta probabilidad de origen automatico antes de su publicacion.
- Investigacion forense de texto: equipos de seguridad pueden emplear el modelo para analizar corpus y agrupar textos por patrones de autoria, apoyando peritajes.
- Cumplimiento normativo de trazabilidad: empresas sujetas a requisitos de transparencia sobre contenido sintetico pueden integrar el modelo en pipelines de auditoria de documentos.
- Deteccion de fraude academico: instituciones educativas podrian usar la senal de atribucion como indicio complementario (no como prueba unica) en revisiones de trabajos.
- Analisis de datasets sinteticos: investigadores que construyen corpus pueden usar ForgePrint-4B para clasificar la procedencia de muestras y filtrar datos generados por modelos concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA pesa aproximadamente 0,7 GB; el modelo base Gemma 3 4B-IT requiere en torno a 8 GB en FP16 y unos 3-4 GB en cuantizacion de 4 bits.
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para despliegues con mayor throughput; una RTX 3060 de 12 GB seria suficiente para inferencia en cuantizacion.
- Cabe en GPU de consumo: si, siempre que se disponga de al menos 8 GB de VRAM para el base en FP16 o 4-6 GB en cuantizacion de 4 bits.
- Opciones de despliegue: carga del adaptador con PEFT sobre transformers; vLLM y TGI pueden servir el adaptador si se fusiona con el base o se usa soporte de LoRA; llama.cpp/Ollama requeririan fusionar y convertir los pesos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ForgePrint-4B | Adaptador sobre 4B | No disponible | Atribucion de autoria y procedencia | Gemma | Gated en HF |
| google/gemma-3-4b-it | 4B | No disponible en esta ficha | Instruccion generalista | Gemma | Publico en HF |
| Detectores de texto IA comerciales (p. ej. clasificadores propietarios) | No disponible | No aplica | Deteccion de texto generado | Propietaria | API de pago |

No se dispone de datos de rendimiento comparativo entre ForgePrint-4B y alternativas; la comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Especializacion estrecha: al ser un adaptador LoRA, su rendimiento fuera de la tarea de atribucion puede ser inferior al del modelo base.
- Idioma: solo se declara soporte de ingles; su uso en castellano no esta validado.
- Sesgos: no documentados, pero hereda los del modelo base Gemma 3 4B-IT.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; las conclusiones de atribucion deben tratarse como senales probabilisticas, no como pruebas definitivas.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de Google, con restricciones y obligaciones especificas; revisar antes de desplegar en produccion.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que anade friccion a la adopcion.
- Ausencia de benchmarks publicos: no hay evidencia cuantitativa de su calidad frente a alternativas.
- Fecha de creacion futura (2026-12-10) en los metadatos: conviene verificar la vigencia y el mantenimiento del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/HaohanYuan01/ForgePrint-4B
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Paper referenciado (tag arXiv): arxiv:2609.38831 (contenido no disponible en la informacion proporcionada)
