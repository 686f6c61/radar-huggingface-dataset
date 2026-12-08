# Coldstack/anti-slop-editor-v1-9b

## Resumen

`anti-slop-editor-v1-9b` es un adaptador LoRA en formato GGUF desarrollado por Coldstack que se aplica sobre el modelo base `Qwen/Qwen3.5-9B`. Su funcion es reescribir borradores generados por IA, cargados de cliches y muletillas, y convertirlos en prosa clara y directa en ingles, sin palabras de relleno, sin preambulos y preservando de forma estricta los datos numericos del texto original. El adaptador pesa 64,5 MB (64.508.320 bytes, 304 tensores, rango 16) y se distribuye bajo licencia Apache-2.0.

La propuesta es deliberadamente estrecha: no es un modelo generalista, sino un "cartucho" intercambiable que se inyecta en el modelo base mediante `llama.cpp` (`llama-server --lora`) o la herramienta propia `cold-cartridge`. El autor lo presenta como un componente de un ecosistema (ColdCartridge) con verificacion criptografica de bundles, escaneo de seguridad estatico y certificacion de evaluaciones firmadas.

Su relevancia practica esta en el nicho de la edicion de texto automatizada: el autor publica una evaluacion determinista sobre 46 pasajes reservados en la que el adaptador pasa las 6 puertas automaticas en el 100% de los casos, frente al 17,4% del modelo base sin adaptar. El modelo solo declara soporte de ingles y no publica datos de arquitectura propios, ya que hereda los del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16, 304 tensores) sobre transformer `Qwen/Qwen3.5-9B`; arquitectura del base no detallada en la informacion disponible |
| Parametros totales | 32.243.712 (adaptador); el modelo base se denomina Qwen3.5-9B, tamano exacto no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 8192`) |
| Tipos de cuantizacion | GGUF (adaptador); cuantizaciones del base no especificadas (ejemplo con Q4_K_M) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 (`commercial_safe: true`) |
| Formato de pesos | GGUF (adaptador LoRA); safetensors no disponible |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 con 304 tensores, empaquetado como GGUF para cargarse junto al modelo base `Qwen/Qwen3.5-9B` (con `base_sha256` fijado en `03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8`). No se especifica la arquitectura interna del base (atencion, MoE, hibrida) en la informacion disponible; el adaptador hereda la del modelo sobre el que se aplica.

El entrenamiento se realizo con SFT seguido de DPO on-policy sobre un corpus 100% de prosa publica con licencia abierta: 214 pasajes de entrenamiento, 28 de desarrollo y 46 reservados para evaluacion, procedentes de digital.gov (dominio publico), Google Technical Writing (CC BY 4.0), PEPs de Python (CC0-1.0) y Our World in Data (CC BY 4.0). El autor declara cero escritos privados de usuarios, cero objetivos generados por modelos propietarios y cero terminos de recompensa basados en detectores de IA. Los hashes de las fuentes estan en `PROVENANCE.json`. El bundle incluye firma criptografica, escaneo estatico limpio (0 hallazgos) y un recibo de evaluacion firmado.

## Capacidades

- Reescritura de prosa: transforma borradores rigidos o cliches en texto directo y cotidiano en ingles.
- Eliminacion de cliches de IA: el autor reporta 100% de pasajes sin cliches en su conjunto de evaluacion.
- Eliminacion de em dashes: metrica `em_per_1k` de 0,00 en el adaptador frente a 1,48/1k en el base.
- Supresion de preambulos: no anade introducciones ni formulas de cortesia antes del texto.
- Bloqueo de hechos: conserva el 100% de las cifras exactas y no inventa numeros nuevos.
- Reescritura concisa: ratio de longitud medio de 0,561 frente a 0,780 del base (reduccion de aproximadamente el 44% de relleno).
- Sin soporte declarado de tool calling, agentes, vision, audio ni modo de razonamiento explicito.
- Multilingue: solo ingles.

## Casos de uso

- Edicion de articulos y blogs: se aplica como paso final de un pipeline de generacion para eliminar muletillas y preambulos antes de publicar, manteniendo intactas las cifras del borrador.
- Limpieza de documentacion tecnica: reescribe notas generadas por asistentes en un registro directo, util para equipos que publican guias y manuales en ingles.
- Normalizacion de tono en comunicaciones internas: convierte correos y anuncios redactados por IA en mensajes concisos sin frases hechas.
- Preprocesado antes de revision humana: reduce la carga de edicion al eliminar el 44% de relleno medido por el autor, de modo que el editor revisa solo contenido sustantivo.
- Control de calidad editorial automatizado: al pasar las 6 puertas deterministas en el 100% de los pasajes de evaluacion, puede usarse como filtro previo en flujos de publicacion con verificacion automatica.
- Integracion en herramientas locales: al ser un GGUF de 64,5 MB, se carga con `llama-server --lora` en cualquier maquina que ya ejecute Qwen3.5-9B, sin infraestructura adicional.
- Conservacion de datos en informes: el bloqueo de hechos permite reescribir resumenes financieros o tecnicos sin riesgo de alterar cifras, siempre con revision humana posterior.

## Benchmarks y rendimiento

Evaluacion determinista del autor (`seed=42`) sobre 46 pasajes reservados con licencia abierta:

| Metrica (46 pasajes no vistos) | Qwen3.5-9B base | anti-slop-editor-v1-9b | Delta |
|---|---:|---:|---:|
| Tasa de paso de las 6 puertas | 8/46 (17,4%) | 46/46 (100,0%) | +82,6 pts |
| Cero cliches de IA | 23,9% | 100,0% | +76,1 pts |
| Cero muletillas de antithesis | 80,4% | 100,0% | +19,6 pts |
| Cero em dashes (`em_per_1k`) | 82,6% (1,48/1k) | 100,0% (0,00/1k) | +17,4 pts |
| Bloqueo de hechos (cifras exactas / cero inventadas) | 100,0% / 100,0% | 100,0% / 100,0% | 0,0 pts |
| Cero preambulo / cero 8-gramas copiados | 100,0% / 100,0% | 100,0% / 100,0% | 0,0 pts |
| Reescritura concisa (`avg_len_ratio`) | 80,4% (0,780) | 100,0% (0,561) | +19,6 pts |

Frontier Showdown A (20 comprobaciones deterministas y evaluacion ciega de pulido):

| Sistema | Paso determinista (20) | Primeros puestos ciegos (de 10) | Puntuacion ciega de pulido |
|---|---:|---:|---:|
| anti-slop-editor-v1-9b (64,5 MB, 9B) | 20/20 (100,0%) | 3/10 | 4,58/5,00 |
| claude-sonnet-5-5 (referencia) | 20/20 (100,0%) | - | 4,78/5,00 |
| gpt-6-luna (referencia) | 19/20 (95,0%) | - | 4,82/5,00 |

Los datos proceden exclusivamente de la model card del autor; no hay evaluaciones independientes en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 64,5 MB; el requisito real lo marca el modelo base Qwen3.5-9B.
- VRAM estimada para el base en Q4_K_M: aproximadamente 6-7 GB, compatible con GPU de consumo de 8 GB o mas (RTX 3060 Ti, 4060 Ti, 4070, 4080, 4090).
- En precision completa (FP16) el base de 9B requiere del orden de 18-20 GB de VRAM (A100 40 GB, H100, L40S); estimacion orientativa, no publicada por el autor.
- Despliegue: `llama.cpp` (`llama-server --lora`), herramienta `cold-cartridge`, o cualquier servidor GPU alojado que ejecute Qwen3.5-9B. vLLM, TGI y Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anti-slop-editor-v1-9b | 32,2 M (adaptador LoRA) + base 9B | no disponible | Edicion anti-cliches en ingles | Apache-2.0 | Hugging Face |
| Qwen3.5-9B (base sin adaptar) | 9B (aproximado por el nombre) | no disponible | Modelo generalista | no disponible en esta ficha | Hugging Face |
| claude-sonnet-5-5 | no disponible | no disponible | Modelo frontera en la nube | propietaria | API |
| gpt-6-luna | no disponible | no disponible | Modelo frontera en la nube | propietaria | API |

La comparacion con los modelos frontera procede de la evaluacion del propio autor (seccion de benchmarks). No se dispone de otros adaptadores de edicion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona en ingles; no se declara soporte de otros idiomas.
- Es un adaptador, no un modelo autonomo: requiere cargar Qwen3.5-9B y su `base_sha256` concreto; otras versiones del base pueden degradar el comportamiento.
- Los benchmarks son autoevaluados por el autor con sus propias puertas deterministas y su propio conjunto de 46 pasajes; no hay validacion independiente.
- En pulido ciego de prosa queda por debajo de los modelos frontera comparados (4,58/5 frente a 4,78 y 4,82), segun el propio autor.
- Riesgo de alucinacion heredado del modelo base; el bloqueo de hechos se limita a conservar cifras, no a verificar su veracidad.
- El corpus de entrenamiento es pequeno (214 pasajes), lo que puede limitar la generalizacion a registros muy distintos (legal, cientifico denso, creativo).
- Licencia Apache-2.0 con `commercial_safe: true`, pero el uso comercial del modelo base Qwen3.5-9B debe verificarse por separado.
- El ecosistema `cold-cartridge` y la certificacion de evaluaciones son herramientas del propio autor; la confianza en la firma depende de aceptar su clave publica.
- No se declaran sesgos especificos; al entrenar solo con prosa publica institucional y tecnica, el estilo resultante puede sonar uniforme.

## Enlaces

- Hugging Face: https://huggingface.co/Coldstack/anti-slop-editor-v1-9b
- Release v1.3.4 en GitHub: https://github.com/coldstack-dev/cold-cartridges/releases/tag/v1.3.4
- Sitio de ColdStack: https://coldstack.dev
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
