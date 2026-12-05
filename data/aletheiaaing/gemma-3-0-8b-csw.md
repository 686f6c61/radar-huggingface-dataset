# AletheiaAING/gemma-3-0.8b-csw

## Resumen

gemma-3-0.8b-csw es un modelo de generacion de texto derivado de google/gemma-3-1b-it, publicado por AletheiaAING como cuantizacion GGUF de 8 bits (Q8_0) del modelo base, con un vocabulario recortado que reduce el peso a unos 877 MB y 822 millones de parametros reales. Su proposito no es la generacion generalista, sino dos tareas muy especificas sobre 37 lenguas africanas: code-switching controlado (mezclar dos idiomas dentro de una misma frase al estilo del habla real) y reescritura idiomatica (convertir texto plano en lenguaje coloquial lleno de expresiones y refranes).

El modelo se distribuye exclusivamente en formato GGUF y esta pensado para ejecutarse en CPU de portatil mediante llama.cpp, sin necesidad de GPU. Esto lo situa en un nicho de bajo coste computacional: generacion de datos sinteticos, aumentacion de corpus para ASR/TTS, pruebas de robustez de sistemas multilingues y creacion de material para aprendizaje de idiomas.

La relevancia actual radica en la escasez de recursos para lenguas africanas de bajos recursos y, en particular, para fenomenos de mezcla de codigos, que son la norma en la comunicacion real pero estan practicamente ausentes en los corpus de entrenamiento convencionales. El modelo expone esta capacidad mediante un protocolo de prompts con etiquetas explicitas y una salida estructurada que marca los tramos mezclados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Gemma 3), cuantizado GGUF Q8_0 |
| Parametros totales | 822.510.208 (0,82B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico fichero publicado: csw-gemma3-1b-rl3-pruned-Q8_0.gguf) |
| Idiomas soportados | 37 lenguas africanas: yo, ha, ig, sw, zu, xh, af, am, so, rw, ln, lg, sn, ny, st, tn, mg, wo, ee, tw, om, ti (etiquetas de la model card; la lista completa de 37 no se detalla) |
| Licencia | other (uso comercial y no comercial con atribucion a AletheiaAING; aplican ademas los Gemma Terms of Use) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-1b-it, un transformer decoder-only denso de la familia Gemma 3, y se distribuye como cuantizacion de 8 bits en formato GGUF. El autor indica que se ha aplicado un recorte de vocabulario (vocabulary pruning) que reduce el tamano del fichero a 877 MB manteniendo unos 0,82B parametros. El nombre del fichero (csw-gemma3-1b-rl3-pruned-Q8_0.gguf) sugiere un proceso de ajuste con refuerzo (RL) en su tercera iteracion sobre el modelo base, aunque la model card no documenta el dataset, el numero de tokens de entrenamiento ni la composicion de los datos.

La innovacion principal no es arquitectonica sino de interfaz: el modelo se controla mediante un protocolo de etiquetas en el prompt (`<hm>` para code-switching, `<ood>` para reescritura idiomatica, codigos ISO de tres letras entre angulos para los idiomas) y produce una salida estructurada con un bloque `<dev>` que enumera las expresiones mezcladas o los idiotismos utilizados antes del texto generado. Este diseno convierte al modelo en una herramienta de generacion de datos etiquetados, no solo de texto. No se documentan detalles sobre RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Code-switching controlado: genera texto que mezcla una lengua base con una lengua secundaria, respetando el registro oral real (por ejemplo, yoruba con insertos en ingles).
- Reescritura idiomatica: transforma texto plano en versiones coloquiales con refranes, comparaciones y expresiones propias de hablantes nativos.
- Transformacion cruzada: acepta entrada en ingles (`eng_`), en la lengua base (`m_`) o ya mezclada (`hm_ood`) y produce la variante solicitada.
- Etiquetado de spans: el bloque `<dev>` de la salida marca las frases mezcladas o los idiotismos empleados, lo que permite usarlo como generador de datos etiquetados para detectores de code-switching.
- Cobertura multilingue en 37 lenguas africanas, con pares de mezcla predefinidos en la tabla de idiomas del autor.
- Generacion de texto conversacional e instruccional en el formato de un unico turno de usuario, sin system prompt.
- No realiza traduccion convencional: el autor lo indica explicitamente y remite a modelos de traduccion para esa tarea.

## Casos de uso

- Generacion de datos de chat code-switched: a partir de instrucciones en ingles o en una sola lengua, producir variantes mezcladas (`eng_hm`, `m_hm`) para entrenar asistentes que entiendan como escriben realmente los usuarios bilingues.
- Aumentacion de corpus para ASR y TTS: generar frases mezcladas para guiones de grabacion y texto de entrenamiento, con revision posterior por hablantes nativos.
- Pruebas de robustez de sistemas multilingues: crear entradas mixtas para evaluar chatbots, traductores, detectores de idioma y modelos de NER o analisis de sentimiento frente a la mezcla de codigos.
- Entrenamiento y evaluacion de detectores de code-switching: el bloque `<dev>` proporciona spans etiquetados directamente utilizables como supervision.
- Redaccion de copy y dialogos con tono natural: reescritura idiomatica (`ood`) de textos planos para narrativa, dialogos de videojuegos, publicaciones sociales o publicidad, con revision humana.
- Material de aprendizaje de idiomas: mostrar a estudiantes como los hablantes nativos mezclan lenguas y que refranes emplean en contextos cotidianos.
- Generacion de datos sinteticos a escala para ajuste de modelos propios: muestreo multiple por prompt y filtrado o seleccion por MBR antes de incorporar los datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el autor indica que funciona en la CPU de un portatil convencional con llama.cpp, sin GPU.
- VRAM estimada: no aplica en CPU; en GPU, el fichero Q8_0 de 877 MB requiere aproximadamente 1-1,5 GB de memoria considerando overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM puede alojarlo; no se requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas de gama baja y media (GTX 1050 Ti en adelante, iGPU con memoria compartida suficiente).
- Opciones de despliegue: llama.cpp (libreria declarada), Ollama y cualquier runtime compatible con GGUF; endpoints compatibles segun los tags del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| gemma-3-0.8b-csw | 0,82B | no disponible | Code-switching e idiomatismos en 37 lenguas africanas | other (atribucion + Gemma Terms) | GGUF Q8_0 |
| google/gemma-3-1b-it | 1B | no disponible | Generacion e instrucciones generalistas | Gemma Terms of Use | safetensors y GGUF |
| Modelos de traduccion para lenguas africanas (p. ej. NLLB) | variable | variable | Traduccion multilingue | variable (a menudo CC-BY-NC) | safetensors |

La comparacion con NLLB es solo orientativa: este modelo no traduce, sino que transforma el registro y mezcla lenguas, por lo que cubre una funcion distinta. No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de traduccion: el autor lo declara explicitamente; usarlo para traducir produce resultados fuera de su dominio.
- Protocolo de prompt estricto: requiere un unico mensaje de usuario sin system prompt, codigos ISO de tres letras entre angulos, dos espacios tras los dos puntos y el tokenizer del repositorio; desviarse degrada la salida.
- Salidas potencialmente invalidas: si falta el bloque `<dev>`, el autor recomienda descartar la salida y volver a muestrear, lo que implica necesidad de validacion en produccion.
- Contenido generado por maquina: el autor advierte que todo el texto es sintetico y debe filtrarse y revisarse por hablantes nativos antes de usarlo.
- Riesgo de alucinacion y de idiotismos mal formados: al ser un modelo de 0,82B ajustado para un dominio estrecho, la fidelidad semantica y la naturalidad de las expresiones no estan garantizadas.
- Cobertura limitada a los pares de mezcla documentados en la tabla de idiomas del autor; no se especifican todos los pares disponibles.
- Licencia con obligaciones: uso comercial permitido con atribucion a AletheiaAING y cumplimiento adicional de los Gemma Terms of Use; debe conservarse el aviso de licencia.
- Sesgos: no documentados en la informacion disponible; cabe esperar los del corpus de ajuste y los del modelo base Gemma.
- Vocabulario recortado: el pruning puede degradar la cobertura lexica frente al modelo base original.
- Longitud de contexto no documentada: no hay garantia sobre el manejo de entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AletheiaAING/gemma-3-0.8b-csw
- Perfil del autor: https://huggingface.co/AletheiaAING
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Gemma Terms of Use: no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
