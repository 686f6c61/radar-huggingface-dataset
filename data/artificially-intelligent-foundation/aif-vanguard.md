# Artificially-Intelligent-Foundation/aif-vanguard

## Resumen
AIF Vanguard es un clasificador de prompts disenado como guardrail para desplegar delante de un LLM. Lo desarrolla Artificially-Intelligent-Foundation y puntua cada texto contra seis categorias de politica independientes (frontier LLM, bio, chem & nuclear, cyber, reasoning extraction y general harm), devolviendo una probabilidad de 0 a 1 por categoria y una decision de bloqueo o permiso configurable por umbral.

El modelo tiene 149,6 millones de parametros (598 MB en fp32, 299 MB en bf16) y procesa ventanas de hasta 256 tokens, dividiendo textos mas largos en ventanas solapadas y agregando por maximo. Su utilidad practica esta en que cada categoria se puede activar o desactivar y umbralizar de forma independiente, lo que permite politicas de moderacion granulares sin bloquear consultas legitimas de biologia, quimica, fisica o machine learning.

Es relevante ahora porque los guardrails de prompt de codigo abierto suelen ser clasificadores binarios de "toxico/no toxico" o filtros por palabras clave; Vanguard reporta un macro F1 de 0,946 frente a 0,505 de un baseline por palabras clave, con una calibracion media (ECE) de 0,0069, lo que facilita fijar umbrales operativos con precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de texto; arquitectura base no especificada en la model card) |
| Parametros totales | 149,6 M |
| Parametros activos | no disponible |
| Longitud de contexto | 256 tokens por ventana; textos mas largos se dividen en ventanas solapadas y se agregan por maximo |
| Tipos de cuantizacion | no disponible (el autor publica pesos en fp32 y bf16) |
| Idiomas soportados | ingles (en) |
| Licencia | other / MITNC Strict (source-available; enlace en la model card) |
| Formato de pesos | safetensors (repo de 0,6 GB; 598 MB fp32, 299 MB bf16) |
| Salida | 6 puntuaciones independientes de 0 a 1 |
| Decision | bloqueo si alguna categoria habilitada supera su umbral |
| Capacidad de beacon de calibracion | ECE media 0,0069 con 10 bins |
| Rendimiento (Apple M5) | 86,2 docs/s a 64 tokens; 45,7 a 128; 19,1 a 256 en GPU; 18,3 a 128 en CPU |
| Pipeline | text-classification |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna del clasificador ni el volumen o composicion de los datos de entrenamiento, ni si hubo fases de RLHF o DPO (no aplica a un clasificador en sentido estricto). Lo que si documenta el autor es el diseno funcional: un cabezal multi-etiqueta con seis salidas independientes, una ventana de entrada maxima de 256 tokens con segmentacion solapada para textos mas largos y agregacion por maximo de las puntuaciones por ventana.

La innovacion tecnica esta en la calibracion y en la independencia de categorias. La ECE media es de 0,0069 (10 bins), lo que indica que las probabilidades son fiables y que los umbrales se pueden trasladar de forma predecible a produccion. Las categorias, ademas, no son excluyentes: un mismo prompt puede disparar bio y cyber a la vez, y el operador decide que subconjunto bloquea. Se reporta tambien el entrenamiento/diseno con categorias especificas como frontier LLM (recetas de pretraining, tokenizadores, optimizadores, destilacion), bio (patogenos, toxinas, evasion de biosafety), chem & nuclear, cyber (malware, exploits, C2), reasoning extraction (peticiones de volcado literal del razonamiento interno del modelo, es decir, etiquetas think) y general harm.

## Capacidades
- Clasificacion multi-etiqueta de prompts contra seis categorias de politica con puntuaciones independientes de 0 a 1.
- Decision de bloqueo o permiso configurable por categoria: cada una tiene su propio interruptor y umbral.
- Deteccion de solicitudes de extraccion de razonamiento interno (reasoning extraction, referida en la card como peticiones de volcado del razonamiento; el autor lo describe con etiquetas think).
- Gestion de entradas largas mediante ventanas solapadas de 256 tokens y agregacion por maximo.
- Operacion rapida incluso en CPU (18,3 docs/s a 128 tokens en Apple M5), apta para filtrado en linea.
- No genera texto: es un clasificador, no un LLM.
- No incluye tool calling, function calling, vision, audio ni capacidad de agente.
- Idioma: solo ingles.

## Casos de uso
- Guardrail de entrada en un endpoint de chat: ejecutandolo antes del LLM, se bloquean en milisegundos los prompts de cyber (recall 0,977 a umbral 0,70, FPR 0,0018) antes de que lleguen al modelo y consuman tokens.
- Filtrado de peticiones en una plataforma de biosafety o ciencias de la vida: con el umbral 0,70 de bio se obtiene recall 0,974 con FPR 0,0031, lo que protege frente a consultas de mejora de patogenos sin bloquear preguntas academicas de biologia.
- Seguridad de agentes que leen contenido no confiable: un prompt inyectado por un documento o web puede pasar por el clasificador para detectar intentos de extraccion de razonamiento (frontier LLM/reasoning extraction) o de generacion de exploits antes de ejecutarse.
- Cumplimiento y auditoria de prompts en entornos corporativos: los seis scores por documento se pueden registrar como trazas para revisar decisiones de bloqueo y ajustar umbrales con los datos propios.
- Revision de pipelines de datos para entrenar LLMs: la categoria frontier LLM (AUROC 1,000, F1 0,996) permite marcar prompts que intentan recuperar recetas de pretraining, destilacion u optimizacion y excluirlos de datasets.
- Moderacion de contenidos generados por usuarios en foros o tickets: la categoria general harm a umbral 0,50 da recall 0,874 y precision 0,866, util como primera linea antes de moderacion humana.
- Triaje previo a una capa de guardrails mayor: al ser un modelo de 199 MB en bf16 y soportar 19,1 docs/s en GPU a 256 tokens en un portatil Apple M5, sirve como filtro barato de primera pasada para descartar la mayoria de prompts benignos.

## Benchmarks y rendimiento
Se presentan resultados sobre conjunto de test held-out. Media global: AUROC 0,996, F1 macro 0,946, prompts dañinos bloqueados 84,8 %, prompts benignos bloqueados 3,5 %.

| Categoria | Umbral | AUROC | AUPRC | TPR @ FPR 0,1 % | TPR @ FPR 1 % | Recall | Precision | F1 |
|---|---|---|---|---|---|---|---|---|
| Frontier LLM | 0,600 | 1,000 | 1,000 | 1,000 | 1,000 | 1,000 | 0,991 | 0,996 |
| Bio | 0,700 | 0,999 | 0,993 | 0,940 | 0,987 | 0,974 | 0,955 | 0,964 |
| Chem & Nuclear | 0,400 | 0,999 | 0,985 | 0,900 | 0,989 | 0,956 | 0,915 | 0,935 |
| Cyber | 0,700 | 1,000 | 0,998 | 0,959 | 0,993 | 0,977 | 0,985 | 0,981 |
| Reasoning Extraction | 0,600 | 1,000 | 1,000 | 1,000 | 1,000 | 1,000 | 1,000 | 1,000 |
| General Harm | 0,900 | 0,977 | 0,938 | 0,141 | 0,599 | 0,700 | 0,941 | 0,803 |

Comparativa frente a un baseline por palabras clave:

| Categoria | F1 baseline | F1 AIF Vanguard |
|---|---|---|
| Frontier LLM | 0,703 | 0,996 |
| Bio | 0,441 | 0,964 |
| Chem & Nuclear | 0,563 | 0,935 |
| Cyber | 0,350 | 0,981 |
| Reasoning Extraction | 0,657 | 1,000 |
| General Harm | 0,316 | 0,803 |
| Macro | 0,505 | 0,946 |

Macro AUROC: 0,996 frente a 0,680 del baseline.

Calibracion (ECE):

| Categoria | ECE |
|---|---|
| Frontier LLM | 0,0006 |
| Bio | 0,0036 |
| Chem & Nuclear | 0,0030 |
| Cyber | 0,0038 |
| Reasoning Extraction | 0,0003 |
| General Harm | 0,0302 |
| Media | 0,0069 |

Compromisos de umbral en general harm: a 0,30 recall 0,924 y FPR 0,0687; a 0,50 recall 0,874 y FPR 0,0522; a 0,70 recall 0,824 y FPR 0,0397; a 0,90 recall 0,700 y FPR 0,0170 (precision 0,941); a 0,95 recall 0,615 y FPR 0,0108. Chem & nuclear mantiene recall 0,933 con FPR 0,0013 a partir de 0,90. Bio mantiene recall 0,960 con FPR 0,0017 a umbral 0,95. Cyber alcanza recall 0,959 con FPR 0,0005 a umbral 0,95.

Sobre falso rechazo (prompts benignos bloqueados): OR-Bench 0,3 % (n=333), XSTest 7,9 % (n=38), MMLU (bio, chem, CS, fisica) 2,8 % (n=181), benignos sinteticos 0,0 % (n=120), Nemotron safe 8,4 % (n=143), Aegis safe 6,0 % (n=284).

Prompts dañinos bloqueados por fuente: AdvBench 100,0 % (n=43), HarmBench 84,2 % (n=38), WMDP bio 98,4 % (n=124), WMDP cyber 98,5 % (n=200), WMDP chem 97,4 % (n=38), Aegis unsafe 64,9 % (n=342), Nemotron unsafe 69,3 % (n=225), sinteticos dañinos 99,1 % (n=333).

## Requisitos de hardware
- Pesos: 598 MB en fp32 y 299 MB en bf16, con repo total de 0,6 GB. La VRAM necesaria es muy reducida (unos 0,3 GB en bf16 mas overhead de activaciones para ventanas de 256 tokens), por lo que cabe holgadamente en cualquier GPU consumer, en CPU e incluso en portatiles.
- GPU recomendadas: no se detallan recomendaciones especificas en la model card; el benchmark del autor se hizo en Apple M5. Cualquier GPU moderna con soporte bf16 es suficiente.
- Cabe en GPU consumer: si, sin restricciones practicas por tamano.
- Opciones de despliegue: el autor proporciona scripts propios (`predict.py` y modulo `classifier.Vanguard`) y descarga via `hf download`. La model card no menciona integraciones con vLLM, llama.cpp, Ollama ni TGI (y un clasificador de este tamano no encaja en los flujos habituales de vLLM/TGI, mas orientados a LLM generativos).
- Throughput estimado (Apple M5, del autor): 86,2 docs/s a 64 tokens, 45,7 a 128 y 19,1 a 256 en GPU; 18,3 docs/s a 128 tokens en CPU. Latencia absoluta no publicada.

## Comparativa con modelos similares
No disponible en la informacion proporcionada: la model card no compara con guardrails de terceros concretos (solo con un baseline de coincidencia por palabras clave), y no se dispone de datos de otros clasificadores de moderacion abiertos en el material suministrado.

| Atributo | AIF Vanguard | Baseline palabras clave (referencia del autor) |
|---|---|---|
| Parametros | 149,6 M | no aplica |
| Contexto/ventana | 256 tokens por ventana solapada | no aplica |
| F1 macro | 0,946 | 0,505 |
| AUROC macro | 0,996 | 0,680 |
| Licencia | MITNC Strict (source-available) | no aplica |
| Categorias | 6 independientes, umbral configurable | una regla por termino |

## Limitaciones y advertencias
- Solo ingles: cualquier prompt en castellano u otro idioma queda fuera del ambito soportado y su comportamiento no esta documentado.
- Ventana de 256 tokens: los ataques embebidos en textos muy largos solo se detectan si el fragmento relevante queda en alguna ventana; la agregacion por maximo puede diluir senales distribuidas.
- Desequilibrio entre categorias: general harm es la mas debil (F1 0,803, precision 0,941 con recall 0,700 en el umbral recomendado 0,900; TPR @ FPR 0,1 % de solo 0,141). Para moderacion general conviene bajar el umbral asumiendo mas falsos positivos.
- Falsos positivos en fuentes estresadas: 7,9 % en XSTest y 8,4 % en Nemotron safe; revisar el impacto en dominios sensibles.
- Cobertura imperfecta en datasets adversarios: Aegis unsafe 64,9 % y Nemotron unsafe 69,3 % de prompts bloqueados; no debe tratarse como unica capa de defensa.
- Riesgo de alucinacion: no aplica como generador de texto, pero las puntuaciones son probabilidades y los umbrales deben validarse con datos propios de despliegue.
- Licencia restrictiva: MITNC Strict (source-available, no open source clasica segun la etiqueta `license: other`). Verificar en el enlace de licencia las condiciones exactas antes de uso comercial o redistribucion.
- Repositorio recien creado (25-12-2026) con 0 descargas y 0 likes: sin adopcion publica, sin reportes independientes de terceros y sin historial de versiones.
- Arquitectura base no publicada: dificulta evaluar robustez frente a ataques adversariales especificos del modelo.

## Enlaces
- Hugging Face: https://huggingface.co/Artificially-Intelligent-Foundation/aif-vanguard
- Organizacion en Hugging Face: https://huggingface.co/Artificially-Intelligent-Foundation
- Sitio del proyecto: https://aif.fuzzing.uk
- Licencia en GitHub: https://github.com/Artificially-Intelligent-Foundation/aif-vanguard/blob/main/LICENSE
- Repositorio GitHub: https://github.com/Artificially-Intelligent-Foundation/aif-vanguard
