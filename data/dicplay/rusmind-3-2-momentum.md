# DICPlay/RusMind-3.2-Momentum

## Resumen

RusMind 3.2 Momentum es un modelo de lenguaje afinado por DICPlay (Rusia) a partir de google/gemma-4-E2B-it, orientado a inferencia local en dispositivos (moviles y PC de gama baja) sin conexion a internet. Se distribuye exclusivamente en formato GGUF y esta pensado para su uso en llama.cpp, LM Studio, Ollama o directamente en navegador mediante una build propia (wllama) en rusmind.ru. El modelo declara 4.647.450.147 parametros totales en pesos safetensors, aunque el autor lo describe como una variante "ligera" y publica ficheros cuantizados de 2,5 a 5,0 GB.

El foco del modelo es el ruso como idioma principal y el ingles como secundario. DICPlay indica que el afinado se realizo sobre datos propios de historia, cultura, legislacion y geografia de Rusia, ademas de conjuntos orientados a "valores familiares tradicionales", lo que condiciona su sesgo editorial. La ventana de contexto declarada en los ficheros para navegador es de 4096 tokens.

Es relevante ahora por su estrategia de distribucion: el autor reporta 41.000 descargas en 30 dias para esta variante y 66.548 para todo el linaje RusMind en octubre de 2026, cifras que situa por encima de modelos abiertos de T-Bank, Sber y Yandex en el mismo periodo. La licencia es propietaria (RusMind License), con uso comercial solo bajo contrato escrito, lo que limita seriamente su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base google/gemma-4-E2B-it; no se detalla en la model card) |
| Parametros totales | 4.647.450.147 (pesos safetensors del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | 4096 tokens (segun ficheros para navegador) |
| Tipos de cuantizacion | Q4_K_M, Q8_0 y variante "Lite" con embeddings reducidos (fichero de 2,5 GB) |
| Idiomas soportados | Ruso (principal), ingles |
| Licencia | RusMind License (DICPlay); modelo base Gemma 4 E2B bajo Apache 2.0 |
| Formato de pesos | GGUF (fichero unico y version troceada en 9 partes de hasta 1 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base google/gemma-4-E2B-it ni detalla la composicion del dataset de afinado. Se indica unicamente que RusMind Momentum es un finetune de Gemma 4 E2B realizado por DICPlay sobre datos propios en ruso y en ingles, centrados en historia y cultura de Rusia, legislacion de la Federacion Rusa, regiones y pueblos del pais, y conjuntos alineados con "valores familiares tradicionales". No se especifica el numero de tokens de entrenamiento, la mezcla exacta del dataset ni si se aplicaron tecnicas de RLHF, DPO o similar.

Tampoco se documentan innovaciones tecnicas propias mas alla del proceso de cuantizacion: el autor menciona "embeddings aligerados" en la variante Lite, sin detallar el metodo. La distribucion troceada en 9 ficheros GGUF de hasta 1 GB responde a la necesidad de cargar el modelo por partes en el navegador, no a una optimizacion de inferencia. No hay informacion sobre atencion lineal, decodificacion especulativa ni otras tecnicas.

## Capacidades

- Generacion de texto conversacional en ruso e ingles, con enfasis declarado en contexto cultural ruso.
- Respuestas a preguntas de conocimiento general, historia, geografia y legislacion de Rusia.
- Ayuda con tareas de estudio y cuestiones cotidianas, segun la model card.
- Modo conversacional multi-turno mediante `llama-cli -cnv` y en la interfaz web de rusmind.ru.
- Ejecucion completamente offline en dispositivo, sin enviar datos a servidores externos.
- Declaracion explicita de incertidumbre ("no lo se") cuando el modelo no esta seguro, segun el autor.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistente personal offline en movil: el fichero Lite de 2,5 GB permite ejecutar el modelo en telefonos de gama media mediante llama.cpp o PocketPal, respondiendo sin conexion y sin exponer las conversaciones a terceros.
- Atencion al ciudadano en kioscos o terminales sin red: con contexto de 4096 tokens puede gestionar consultas breves sobre legislacion o tramites rusos, aunque la ventana limita conversaciones largas.
- Procesamiento de texto en entornos air-gapped: instituciones que no pueden enviar datos a la nube pueden desplegar el GGUF Q4_K_M (3,4 GB) en equipos de sobremesa con llama.cpp.
- Generacion de borradores en ruso: redaccion de textos breves, resumenes o respuestas a correos con un tono culturalmente adaptado, adecuado para usuarios que trabajan principalmente en ruso.
- Integracion en aplicaciones de escritorio: el formato GGUF y la compatibilidad con LM Studio u Ollama permiten incrustarlo en herramientas locales de productividad sin infraestructura de servidor.
- Educacion y practica de idiomas: conversacion guiada en ruso para estudiantes, con la ventaja de que el modelo funciona en un portatil modesto y sin coste de API.
- Prototipado rapido de chatbots en ruso: util para validar flujos conversacionales antes de migrar a un modelo mayor, siempre que el uso sea no comercial por la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 2,5 GB para el fichero Lite, 3,4 GB para Q4_K_M y 5,0 GB para Q8_0, mas overhead del runtime.
- Cabe en GPUs de consumo: cualquier GPU con 4-6 GB de VRAM puede ejecutar Q4_K_M; el fichero Lite esta pensado para moviles y PC de gama baja.
- GPUs recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090); el perfil del modelo es consumer y edge, no datacenter.
- Opciones de despliegue: llama.cpp (`llama-cli`), LM Studio, Ollama, PocketPal, wllama en navegador y la web oficial rusmind.ru.
- Latencia y throughput: no disponibles. El autor solo afirma que "responde rapido" en telefonos y PC modestos, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| RusMind 3.2 Momentum | 4,65 B (base) | 4096 | ru, en | RusMind License (comercial bajo contrato) | GGUF |
| Gemma 4 E2B (base) | No disponible en la informacion | No disponible | Multilingue (segun Google) | Apache 2.0 | safetensors y derivados |
| RusMind Vspyshka (misma familia) | No disponible | No disponible | ru, en | RusMind License | GGUF |
| RusMind Znanie (misma familia) | No disponible | No disponible | ru, en | RusMind License | No disponible (cloud) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgo editorial: el afinado incluye datos orientados a "valores familiares tradicionales" y a una narrativa concreta de historia y legislacion rusa, lo que puede producir respuestas parciales en temas politicos, sociales o historicos.
- Riesgo de alucinacion: al ser un modelo de ~4,6 B de parametros, la precision factual en dominios especializados es limitada; el autor reconoce que el modelo declara incertidumbre, pero no hay evaluacion publica que lo respalde.
- Contexto corto: 4096 tokens restringen conversaciones largas, analisis de documentos extensos y tareas de agente multi-paso.
- Cobertura linguistica: ruso e ingles unicamente; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera deficiente.
- Licencia restrictiva: el uso comercial, la redistribucion, la publicacion de versiones modificadas o afinadas y la integracion en productos requieren contrato escrito con DICPlay. Esto excluye la mayoria de usos en produccion sin negociacion previa.
- Sin soporte documentado de tool calling ni agentes: no apto para pipelines que requieran function calling.
- Ausencia de benchmarks: no hay MMLU, HumanEval, GSM8K ni evaluaciones independientes publicadas, lo que impide verificar las afirmaciones de calidad del autor.
- Las cifras de descargas y comparaciones con T-Bank, Sber y Yandex proceden del propio autor y no son verificables de forma independiente en la informacion disponible.
- Aviso del autor: las respuestas sobre medicina, derecho y finanzas son solo informativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-3.2-Momentum
- Demo web: https://rusmind.ru
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio de versiones anteriores: https://huggingface.co/DICPlay/RusMind-Momentum
- Modelo Zernyshko 2.0.1: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- Modelo Malysh 4.7: https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- Modelo Vspyshka: https://huggingface.co/DICPlay/RusMind-Vspyshka
- Modelo Sokol 4.7: https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Modelo Znanie: https://huggingface.co/DICPlay/RusMind-Znanie
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Fichero Q4_K_M: https://huggingface.co/DICPlay/RusMind-3.2-Momentum/blob/main/RusMind-Momentum-3.2-Q4_K_M.gguf
- Fichero Q8_0: https://huggingface.co/DICPlay/RusMind-3.2-Momentum/blob/main/RusMind-Momentum-3.2-Q8_0.gguf
- Fichero Lite: https://huggingface.co/DICPlay/RusMind-3.2-Momentum/blob/main/RusMind-Momentum-3.2-Lite.gguf
