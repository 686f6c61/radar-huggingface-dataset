# dimpablo/ThusSpokeZarathustra

## Resumen

ThusSpokeZarathustra es un modelo de lenguaje compacto de 12,3 millones de parametros desarrollado por dimpablo, orientado a la linguistica historica del avestan y su relacion con el osetio. Se construye destilando un profesor de difusion discreta (`DLMForMD`, basado en MiniMind-Diffusion) en un esqueleto causal de arquitectura Qwen3, produciendo pesos GGUF compatibles con llama.cpp.

El modelo genera texto en avestan con transliteracion latina estandar, tanto en continuacion de versos canonicos como en una variante simplificada ("Simple Avestan") apoyada en cognados osetios, ademas de espejos foneticos en osetio cirilico. Su relevancia radica en que aborda un nicho practicamente sin cobertura en modelos abiertos: la generacion y el estudio asistido de lenguas iranias antiguas con recursos muy limitados, en un regimen de baja disponibilidad de datos.

El repositorio incluye tambien la base de datos relacional de la Avesta (`avesta.db`), el checkpoint del profesor de difusion, tablas de paralelos fonetico-semanticos avestan-osetio y una demo web de la Yasna 44, lo que convierte el lanzamiento en un paquete completo de investigacion mas que en un modelo aislado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen3 (`Qwen3ForCausalLM`), derivado por destilacion de un transformer de difusion enmascarada (`DLMForMD` / MiniMind-Diffusion) |
| Parametros totales | 12.342.912 (12,3 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 y Q8_0 (GGUF) |
| Idiomas soportados | Avestan (ae), osetio (os), ruso (ru) |
| Licencia | BUSL-1.1 (Business Source License 1.1), con cambio a Apache-2.0 el 2030-12-27 |
| Formato de pesos | GGUF (F16 y Q8_0); checkpoint del profesor en PyTorch (`.pth`) |

## Arquitectura y entrenamiento

El modelo parte de un transformer de difusion enmascarada bidireccional (`DLMForMD`, arquitectura MiniMind-Diffusion de Jingyao Gong) que actua como profesor. Mediante una transferencia isomorfa de pesos, el profesor se traslada a un esqueleto causal Qwen3 y se somete a un proceso de destilacion denominado CrossDLM. El resultado es un modelo autoregresivo de 12,3 M de parametros que hereda el conocimiento del espacio de difusion pero se ejecuta con decodificacion causal estandar, lo que permite usarlo en llama.cpp.

El entrenamiento se ha realizado en regimen de datos limitados (data-constrained regime) sobre un corpus de texto avestan, con tokenizador BPE propio entrenado para este dominio y almacenado junto al checkpoint del profesor (`tokenizer.json`). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La parte de datos incluye textos canonicos de la Avesta, analisis morfologico del Corpus Avesticum Berolinense (CAB), diccionarios bilingues y una tabla de cognados iranios.

## Capacidades

- Generacion de texto en avestan con transliteracion latina estandar, incluyendo continuacion de versos del canon.
- Generacion de "Simple Avestan", una variante simplificada puente entre avestan y osetio mediante cognados.
- Generacion de espejos foneticos en osetio cirilico a partir de texto avestan.
- Aceptacion de texto de entrada en avestan sin diacriticos (por ejemplo, `tat thwa peresa ahura mazda`).
- Capacidad conversacional basica y seguimiento de instrucciones en ruso (segun los ejemplos de prompts de la model card).
- Reescritura y parafrasis controlada de pasajes de la Avesta (Yasna 44, Yasna 27).
- No dispone de soporte documentado de tool calling, function calling ni de modo de razonamiento o etiquetas think.
- No dispone de capacidades de vision, audio ni agentes multi-paso.
- Capacidades multilingues limitadas a los tres idiomas indicados (ae, os, ru).

## Casos de uso

- Investigacion en linguistica historica: generar hipotesis de continuacion de versos avesticos para compararlas con el corpus canonico y evaluar la coherencia morfologica del modelo en un contexto academico.
- Docencia y divulgacion de las lenguas iranias: producir explicaciones en Simple Avestan o traducciones aproximadas al osetio cirilico para ilustrar paralelismos entre las dos lenguas.
- Analisis de cognados avestan-osetio: usar las tablas `avesta_to_oss_pmi.tsv` y `avesta_to_oss_ipa.tsv` junto con el modelo para generar y revisar pares lexicos candidatos en un flujo de trabajo linguistico.
- Simulacion de vocalizacion o recitacion arcaica: generar cadenas en transliteracion latina coherentes con la metrica de la Avesta para proyectos de literatura experimental o reconstruccion historica.
- Experimentacion con destilacion de difusion a causal: el repositorio incluye tanto el profesor (`avesta_dlm_ft_final.pth`) como el alumno GGUF, lo que permite reproducir y estudiar la transferencia de pesos en un caso de 12 M de parametros, asequible en una sola maquina.
- Prototipado rapido en CPU: con ~220-270 tokens/s en CPU y pesos de decenas de MB, sirve para probar pipelines de generacion en entornos sin GPU en tareas de demostracion o evaluacion.
- Generacion de datos sinteticos de bajo coste: producir pares avestan-osetio para augmentar corpus pequenos en proyectos de traduccion automatica de lenguas historicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento explicito en la model card es la velocidad de inferencia en CPU: aproximadamente 220-270 tokens por segundo.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 100 MB en F16 (12,3 M de parametros, ~25 MB de pesos) y aun menor en Q8_0; en la practica el cuello de botella no es memoria sino el proceso de muestreo.
- GPU recomendadas: cualquier GPU, incluso integrada; no requiere aceleracion para funcionar.
- Cabe ampliamente en GPU de consumo (RTX 4090, RTX 3060, portatiles con GPU integrada) y se ejecuta tambien en CPU sin problemas.
- Opciones de despliegue: llama.cpp (`llama-completion`, `llama-cli`) con pesos GGUF; compilacion para CPU o CUDA. Tamano del repositorio: aproximadamente 0,1 GB.
- Latencia y throughput estimados: 220-270 tokens/s en CPU, segun la model card. No se han publicado cifras para GPU.
- Almacenamiento: el repositorio completo ocupa ~0,1 GB, incluyendo GGUF, checkpoint del profesor (`.pth`), base de datos `avesta.db` y tablas TSV.

## Comparativa con modelos similares

No hay modelos directamente comparables dentro de la misma categoria (traduccion/generacion de lenguas iranias antiguas con destilacion de difusion en 12 M de parametros) en la informacion proporcionada. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| ThusSpokeZarathustra | 12,3 M | no disponible | ae, os, ru | BUSL-1.1 (-> Apache-2.0 en 2030) | Generacion avestan-osetio, destilacion difusion->causal |
| Qwen3 (modelos abiertos) | desde ~0,6 B | varios | multiples | Apache-2.0 (segun variante) | Proposito general, base arquitectonica del esqueleto |
| MiniMind / MiniMind-Diffusion | del orden de millones | no disponible | chino/ingles principalmente | no disponible | Arquitectura base del profesor de difusion |

No se dispone de datos de rendimiento del actual modelo para comparar cuantitativamente con alternativas.

## Limitaciones y advertencias

- Tamano muy reducido (12,3 M de parametros): la coherencia gramatical y semantica sera limitada fuera de los patrones del corpus de entrenamiento, con alto riesgo de alucinacion de formas verbales y terminos.
- Riesgo de alucinacion: al tratarse de un dominio filologico, cualquier texto generado debe validarse contra el corpus canonico (Avesta, CAB); no debe usarse como fuente de traduccion sin revision humana.
- Sesgos: el modelo esta entrenado sobre un corpus historico parcial (textos canonicos, diccionarios, paralelos con el osetio), lo que introduce sesgo hacia la variante representada y hacia el puente lexico avestan-osetio.
- Limitaciones de contexto: la longitud de contexto no esta especificada; los ejemplos de la model card trabajan con fragmentos de pocas lineas (Yasna 44.10, Yasna 27.13), lo que sugiere un contexto efectivo corto.
- Cobertura linguistica restringida: solo avestan (ae), osetio (os) y ruso (ru). No hay garantias de calidad en otras lenguas.
- Sin soporte documentado de tool calling, agentes ni razonamiento multi-paso, lo que descarta usos como asistente general en produccion.
- Licencia BUSL-1.1: restringe el uso comercial durante el periodo previo al 2030-12-27; quien necesite uso comercial debe contactar con el autor (@pigeondoves en Telegram o dimpablo@yandex.ru). El cambio a Apache-2.0 esta programado para esa fecha.
- Los datos auxiliares (`avesta.db`, tablas PMI/IPA) proceden de fuentes academicas (CAB, MiniMind); conviene revisar sus propias condiciones antes de redistribuirlos.
- Las cuantizaciones publicadas se limitan a F16 y Q8_0; no se ofrecen variantes de menor precision, aunque por tamano no son necesarias en la practica.

## Enlaces

- Hugging Face: https://huggingface.co/dimpablo/ThusSpokeZarathustra
- Corpus Avesticum Berolinense (CAB): fuente citada en la model card (sin enlace directo en la informacion disponible)
- MiniMind / MiniMind-Diffusion (Jingyao Gong): fuente citada en la model card (sin enlace directo en la informacion disponible)
- Contacto con el autor: https://t.me/pigeondoves y mailto:dimpablo@yandex.ru
