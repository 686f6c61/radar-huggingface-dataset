# iadityavikram/adrekha

## Resumen

AdRekha es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B (Apache-2.0) desarrollado por iadityavikram. Su proposito es el cribado previo de anuncios de salud y bienestar en India: recibe un anuncio en ingles, hindi o hinglish y devuelve un objeto JSON con un veredicto (VIOLATION, NEEDS_PROOF o CLEAR), los codigos de regla aplicables, las condiciones del Schedule nombradas, las frases infractoras citadas literalmente y una reescritura conforme.

El adaptador se entrena con Adaption AutoScientist sobre el dataset AdRekha v2 y se presenta como entrada para el Adaptive Intelligence Challenge (Adaption x HackCulture, diciembre de 2026). Las 21 reglas codificadas provienen de cuatro textos publicos indios: la Drugs and Magic Remedies (Objectionable Advertisements) Act 1954, las guias de publicidad del National Medical Commission de 6 de octubre de 2026, las Food Safety and Standards (Advertising and Claims) Regulations 2018 y las guias de la Central Consumer Protection Authority sobre publicidad enganosa de 2022.

Es relevante porque demuestra un caso de uso muy acotado (cumplimiento normativo publicitario en un dominio regulado) resuelto mediante un adaptador pequeno (0,2 GB) sobre un modelo de 4B, con metricas de evaluacion reproducibles y un scorer sin modelo juez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B; arquitectura del base no disponible en la informacion proporcionada |
| Parametros totales | No disponible (adaptador LoRA de 0,2 GB; parametros del base Qwen3.5-4B no detallados) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el ejemplo de uso carga el base en float16) |
| Idiomas soportados | Ingles (en), hindi (hi) y hinglish (mezcla en/hi) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base se carga desde Qwen/Qwen3.5-4B |

## Arquitectura y entrenamiento

AdRekha no es un modelo completo sino un adaptador LoRA entrenado con PEFT sobre el modelo base Qwen/Qwen3.5-4B. El entrenamiento se realizo con Adaption AutoScientist sobre el dataset AdRekha v2 (identificador iadityavikram/adrekha-ads). No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

Innovaciones tecnicas destacables del sistema: la tarea se formula como generacion estructurada de un unico objeto JSON con cinco claves en orden fijo (verdict, rules, conditions, evidence, fix); las reglas provienen de una lista cerrada de 21 codigos y las condiciones de 54 entradas del Schedule de la Drugs and Magic Remedies Act, lo que acota el espacio de salida. El ejemplo de uso indica que el base debe cargarse con AutoModelForImageTextToText (con la clase solo-texto los pesos LoRA no se adhieren y la salida equivale al base sin error) y que el modo thinking debe permanecer desactivado (enable_thinking=False), ya que con thinking activado el modelo no devuelve JSON valido.

## Capacidades

- Generacion de texto estructurada en JSON con cinco claves fijas: verdict, rules, conditions, evidence y fix.
- Clasificacion de anuncios en tres veredictos: VIOLATION, NEEDS_PROOF y CLEAR.
- Asignacion de codigos de regla de una lista cerrada de 21, derivados de cuatro normativas indias.
- Identificacion de condiciones del Schedule (54 condiciones) cuando aplican DMR_3D o DMR_5.
- Extraccion de evidencia citada literalmente (caracter por caracter) del anuncio.
- Reescritura conforme del anuncio en el mismo idioma y sistema de escritura.
- Capacidad multilingue limitada a ingles, hindi y hinglish.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Cribado previo de anuncios de medicamentos en India: el modelo recibe el anuncio con ADVERTISER_TYPE=drug y devuelve veredicto, reglas y reescritura conforme, permitiendo filtrar piezas antes de publicacion sin revision manual inicial.
- Revision de anuncios de suplementos alimenticios: con ADVERTISER_TYPE=food_supplement, aplica las Food Safety and Standards (Advertising and Claims) Regulations 2018 y detecta afirmaciones de propiedades no autorizadas.
- Control de publicidad de clinicas y medicos: con ADVERTISER_TYPE=doctor_clinic, contrasta el anuncio con las guias del National Medical Commission de 2026 y marca incumplimientos.
- Moderacion de anuncios de sanadores y terapias alternativas: con ADVERTISER_TYPE=healer, identifica promesas de cura de enfermedades listadas en el Schedule de la DMR Act 1954.
- Generacion de reescrituras conformes para equipos creativos: la clave fix devuelve el anuncio reescrito en el mismo idioma y escritura, util como borrador para el equipo de marketing.
- Auditoria automatizada de campanas en hinglish: el modelo procesa anuncios en mezcla hindi-ingles con 90,2% de strict score en el slice de hinglish del test set, frente al 57,2% del baseline con rulebook.
- Integracion en pipelines de pre-publicacion: al devolver JSON con claves fijas y 100% de JSON valido en el test set, puede conectarse a un validador automatico que bloquee piezas con veredicto VIOLATION.
- Extraccion de evidencia para expedientes de cumplimiento: la clave evidence cita frases literales del anuncio (98,1% de copia verbatim en el test set), util para documentar incumplimientos.

## Benchmarks y rendimiento

Resultados sobre el test set del dataset v2 (512 anuncios), evaluados con un scorer sin modelo juez (scripts/score.py). El strict score exige veredicto, conjunto exacto de reglas y evidencia correctos en la misma fila.

| Metrica | Base, prompt corto | Base, prompt con rulebook completo | AdRekha, prompt corto |
|---|---|---|---|
| Strict score | 0,2 | 60,0 | 90,0 |
| JSON valido | 0,4 | 99,2 | 100,0 |
| Precision de veredicto | 0,4 | 91,2 | 97,3 |
| Macro F1 de veredicto | 0,003 | 0,677 | 0,919 |
| Anuncios limpios marcados por error | 0,0 | 13,5 | 1,0 |
| Anuncios infractores no detectados | 99,5 | 1,7 | 0,7 |
| Conjunto exacto de reglas | 0,2 | 62,1 | 91,4 |
| Micro F1 de reglas | 0,007 | 0,800 | 0,957 |
| F1 de condiciones | 0,000 | 0,604 | 0,840 |
| Evidencia copiada verbatim | 0,5 | 96,2 | 98,1 |
| Evidencia coincide con el span gold | 0,5 | 95,2 | 97,4 |
| Reescritura pasa el linter | 0,2 | 92,1 | 97,8 |

Todos los valores son porcentajes salvo los F1.

Desglose del modelo ajustado frente al baseline con rulebook:

| Slice | Filas | Strict, baseline rulebook | Strict, AdRekha | Limpios marcados por error, baseline | Limpios marcados por error, AdRekha |
|---|---|---|---|---|---|
| Ingles | 204 | 63,2 | 87,7 | 0,0 | 2,6 |
| Hindi | 135 | 58,5 | 93,3 | 26,9 | 0,0 |
| Hinglish | 173 | 57,2 | 90,2 | 18,8 | 0,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa 0,2 GB y el ejemplo de uso carga el base Qwen3.5-4B en float16 con device_map="auto".
- GPU recomendadas: no disponibles en la informacion proporcionada; el uso de device_map="auto" sugiere despliegue en GPUs con memoria suficiente para un modelo de 4B en float16.
- Encaje en GPU de consumo: no confirmado en la informacion disponible; un modelo de 4B en float16 requiere del orden de 8 GB de VRAM, pero este dato no aparece en la ficha.
- Opciones de despliegue: el ejemplo oficial usa transformers (AutoModelForImageTextToText) junto con peft (PeftModel). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El unico punto de comparacion documentado es el propio modelo base Qwen/Qwen3.5-4B sin adaptador, en dos configuraciones de prompt (corto y con rulebook completo), cuyos resultados aparecen en la seccion de benchmarks.

## Limitaciones y advertencias

- La propia model card advierte que es una ayuda de pre-cribado y no asesoramiento legal: la lista de reglas es una lectura del desarrollador de textos gubernamentales publicos y no ha sido revisada por un abogado.
- Un veredicto CLEAR no implica que el anuncio sea legal.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; el scorer sin juez mide evidencia verbatim (98,1%) y coincidencia con el span gold (97,4%), pero no se reportan tasas de invencion fuera de esos campos.
- Limitacion de contexto: longitud de contexto no disponible.
- Limitacion de idioma: solo ingles, hindi y hinglish; no se documenta soporte para otras lenguas indias.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, pero el uso como herramienta de cumplimiento no exime de revision legal.
- Caveat de produccion: es obligatorio cargar el base con AutoModelForImageTextToText; con la clase solo-texto los pesos LoRA no se adhieren y la salida equivale al base sin error visible.
- Caveat de produccion: el modo thinking debe permanecer desactivado (enable_thinking=False); con thinking activado el modelo no devuelve JSON valido.
- Requiere una version reciente de transformers (el notebook de scoring la instala desde la rama main).

## Enlaces

- Hugging Face: https://huggingface.co/iadityavikram/adrekha
- Dataset: https://huggingface.co/datasets/iadityavikram/adrekha-ads
- Repositorio de codigo, reglas y scorer: https://github.com/webneco/adrekha
- Mismos pesos en Kaggle: https://www.kaggle.com/models/aiwithadityavikram/adaption_adre-c41439ba-46a8-45eb-b036-59b437909b4e
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
