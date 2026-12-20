# JanSchachtschabel/Qwen4-35B-A3B-UkisAI-Deutsch-Fix3-Strata

## Resumen

Qwen4-35B-A3B-UkisAI-Deutsch-Fix3-Strata es un paquete comunitario de adaptadores LoRA que se fusionan sobre una copia del tronco cuantizado en GGUF (esquema GSQ-RCO IQ3_S) del modelo ukisai/Swift-Qwen4-35B-A3B, un ajuste fino del Qwen4-35B-A3B original. Lo publica el usuario JanSchachtschabel y no entrena pesos nuevos: reutiliza tres adaptadores Apache-2.0 ya publicados (German-Fix, Multilingual-Fix y langleak-fix) y un script de fusión, con el objetivo de reducir la aparición de caracteres chinos, cirílicos y palabras en inglés dentro de respuestas en alemán.

El paquete está pensado para el motor Strata (Windows 0.2.33 o superior, engine 0.1.83+), que acepta la configuración resultante con una ventana de contexto de 1 millón de tokens. La fusión modifica 191 tensores (190 de atención/GDN más `output.weight`/`lm_head`) y deja 830 tensores byte-idénticos. El autor advierte explícitamente de que no existe medición con langleak-bench para esta cuantización concreta: los datos de fugas de idioma publicados en el repositorio hermano corresponden a la variante ISTA-DASLab y no son trasladables.

Es relevante porque documenta un caso real de deriva lingüística en modelos multilingües de gran tamaño y propone una solución reproducible y verificable (dry-run, `--verify`, SHA-256) sin reentrenamiento, aunque con un coste medible de rendimiento: entre un 7 % y un 8 % menos de tokens por segundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la model card (el nombre del modelo y la referencia a tensores de atención y Gated-DeltaNet, GDN, apuntan a un transformer híbrido con capas de atención lineal; sin confirmar por el autor) |
| Parametros totales | No disponible (el identificador indica 35B, dato no verificado en la model card) |
| Parametros activos | No disponible (el identificador indica A3B, es decir, mezcla de expertos con unos 3B activos, dato no verificado en la model card) |
| Longitud de contexto | 1.000.000 tokens (configuración aceptada por `strata serve --plan`) |
| Tipos de cuantizacion | GGUF con esquema GSQ-RCO IQ3_S (tronco); adaptadores LoRA en F16 |
| Idiomas soportados | Alemán (`de`) como idioma declarado; el propósito del paquete es precisamente suprimir fugas a chino, cirílico e inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tronco cuantizado y adaptadores LoRA en GGUF); script de fusión en Python con numpy |

## Arquitectura y entrenamiento

No hay información sobre la arquitectura interna del modelo base en la model card proporcionada. El documento menciona tensores de atención y de Gated-DeltaNet (GDN), lo que sugiere un diseño híbrido con capas de atención lineal, coherente con la familia Qwen4, pero el autor no detalla capas, dimensiones ni número de expertos. Tampoco se indican datos de entrenamiento del modelo base: ni número de tokens, ni composición del dataset, ni si hubo RLHF o DPO.

Lo que sí está documentado es el proceso de construcción del paquete: se parte de una copia del tronco `ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF` en IQ3_S y se fusionan tres adaptadores LoRA Apache-2.0. El adaptador German-Fix aporta proyecciones de atención y GDN entrenadas con pares de preferencia en alemán y proporciona el script de fusión; Multilingual-Fix actúa únicamente sobre `output.weight` (`lm_head`) para amortiguar alfabetos ajenos; langleak-fix incide sobre las mismas 190 proyecciones de atención y GDN. German-Fix y langleak-fix modifican exactamente los mismos 190 tensores, por lo que su combinación es una composición local, no un arreglo oficial de Qwen ni de Strata. La verificación técnica reportada: 830 tensores sin tocar byte-idénticos y 191 modificados tras el merge con `--verify`.

## Capacidades

- Generación de texto en alemán con supresión de caracteres chinos, cirílicos y palabras en inglés, que es el objetivo declarado del paquete.
- Razonamiento y generación de código heredados del modelo base Qwen4-35B-A3B (no detallados en la model card).
- Ventana de contexto de hasta 1 millón de tokens según la configuración aceptada por Strata.
- Fusión reproducible de adaptadores LoRA mediante script con dry-run, verificación `--verify`, comprobación SHA-256 y descarga con reanudación.
- Despliegue local mediante `strata serve --config ... --port 8080` en Windows.
- Capacidad de razonamiento configurable: la model card menciona que el "reasoning effort" puede influir en la tasa de tokens.
- No se documentan tool calling, function calling, modo agente, visión, audio ni otras capacidades especiales.

## Casos de uso

- Atención al cliente en alemán: el paquete está diseñado para evitar que las respuestas en alemán deriven a caracteres chinos o cirílicos, un fallo visible y desconcertante en producción; con 1 millón de tokens de contexto puede mantener conversaciones multi-turno muy largas con historial extenso.
- Generación de documentación técnica en alemán: al reducir la mezcla de palabras en inglés dentro de textos alemanes, resulta adecuado para manuales, fichas de producto y documentación interna donde la pureza terminológica importa.
- Despliegue local en estación de trabajo Windows: el flujo de instalación con `install.bat`, verificación SHA-256 y arranque mediante `strata serve` permite montar un servidor local en el puerto 8080 sin infraestructura en la nube.
- Evaluación de deriva lingüística: el paquete sirve como caso de estudio reproducible para medir fugas de idioma con langleak-bench, comparando el tronco original frente al fusionado, siempre que se mida sobre esta cuantización concreta.
- Integración en pipelines de procesamiento de texto alemán de gran volumen: con contexto de 1 millón de tokens puede procesar documentos completos o lotes largos en una sola pasada, aceptando la pérdida de aproximadamente un 7-8 % de tokens por segundo.
- Investigación sobre composición de LoRA: los scripts y la verificación de tensores permiten estudiar cómo se combinan adaptadores que tocan los mismos parámetros (German-Fix y langleak-fix comparten 190 tensores) y qué efecto tiene cada uno.
- Prototipado de asistentes en alemán con razonamiento ajustable: el parámetro de esfuerzo de razonamiento permite equilibrar calidad y velocidad según la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor indica explícitamente que no existe medición con langleak-bench para esta cuantización UkisAI; las cifras de 98/180 a 8/180 que aparecen en el repositorio hermano corresponden a la cuantización ISTA-DASLab y no deben trasladarse a este modelo. El único dato de rendimiento reportado es la tasa de decodificación: en el informe de referencia de la cuantización IQ3_S baja de 196 a 182 tok/s (aproximadamente un 7 %), y en comparación directa se situó entre un 7 % y un 8 % por debajo de la variante sin fusionar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El tamaño del repositorio es de 0,1 GB, pero corresponde únicamente a los adaptadores y scripts, no a los pesos del modelo.
- GPU recomendadas: no disponibles. El autor no especifica GPU soportadas por Strata para este paquete.
- Compatibilidad con GPU de consumo: no disponible. La model card solo aclara que la fusión de adaptadores no necesita GPU; el despliegue del modelo sí requiere el motor Strata.
- Almacenamiento: aproximadamente 18 GB libres para el proceso de fusión; los tres adaptadores suman unos 102 MB.
- Opciones de despliegue: `strata serve --config ... --port 8080` sobre Windows con Strata 0.2.33 o superior (engine 0.1.83+). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación de 182 tok/s en el informe de referencia de la cuantización IQ3_S, frente a 196 tok/s sin los adaptadores; se recomienda contar con un 7-8 % menos de tokens por segundo.
- Requisitos de software: Python 3.10+ con numpy para la fusión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-UkisAI-Deutsch-Fix3-Strata (este) | No disponible (identificador 35B-A3B) | 1.000.000 tokens | Apache-2.0 | Adaptadores fusionados sobre tronco GSQ-RCO IQ3_S de UkisAI; sin medición de fugas en esta cuantización |
| Qwen4-35B-A3B-Deutsch-Fix3-Strata (ISTA-DASLab) | No disponible | No disponible | Apache-2.0 | Variante hermana sobre cuantización ISTA-DASLab; dispone de medición langleak-bench (98/180 a 8/180) |
| ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF | No disponible | No disponible | Apache-2.0 | Tronco base sin adaptadores; referencia de 196 tok/s frente a 182 tok/s con adaptadores |
| Qwen/Qwen4-35B-A3B | No disponible | No disponible | No disponible | Modelo original de Qwen, citado como origen de la cadena de ajustes |

No se dispone de datos para comparar rendimiento en benchmarks frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- No existe medición con langleak-bench para esta cuantización; la eficacia del arreglo de fugas de idioma está sin cuantificar en este paquete concreto.
- German-Fix y langleak-fix modifican los mismos 190 tensores de atención y GDN, por lo que la combinación es una composición local y no un arreglo oficial de Qwen, UkisAI ni Strata.
- El paquete no contiene pesos nuevos: todo el comportamiento proviene de los adaptadores publicados por terceros.
- Pérdida de rendimiento de aproximadamente un 7-8 % en tokens por segundo; el esfuerzo de razonamiento puede alterar además la tasa.
- Dependencia exclusiva del motor Strata en Windows (0.2.33 o superior, engine 0.1.83+); no se documentan alternativas de despliegue.
- Idioma declarado únicamente alemán (`de`); no se documenta comportamiento en otros idiomas.
- Riesgo de alucinación no evaluado en la model card.
- Sesgos conocidos: no documentados.
- Licencia Apache-2.0 para el modelo Qwen4, el ajuste de UkisAI, los tres adaptadores y el script de fusión; las atribuciones figuran en el fichero NOTICE.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad.
- El alcance del recuento de parámetros no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/JanSchachtschabel/Qwen4-35B-A3B-UkisAI-Deutsch-Fix3-Strata
- Variante ISTA-DASLab con medición de fugas: https://huggingface.co/JanSchachtschabel/Qwen4-35B-A3B-Deutsch-Fix3-Strata
- Artículo en Medium: https://medium.com/@janschachtschabel/when-qwen4-answers-in-german-and-suddenly-writes-chinese-characters-a-strata-update-9aa06be31fb3
- Strata (motor): https://github.com/Niko1221/Strata
- Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base UkisAI Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Cuantización GSQ-RCO de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- German-Fix LoRA y script de fusión: https://huggingface.co/Max77788990/Qwen4-35B-A3B-German-Fix-LoRA
- Multilingual-Fix LoRA: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- langleak-fix LoRA: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- langleak-bench: https://github.com/baguvics/langleak-bench
