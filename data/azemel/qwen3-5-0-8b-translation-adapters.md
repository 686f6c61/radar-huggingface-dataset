# azemel/Qwen3.5-0.8B-translation-adapters

## Resumen

Los adaptadores de traduccion para Qwen3.5-0.8B en Core ML cuantizado a 4 bits son un conjunto de ficheros LoRA publicados por el usuario azemel que especializan el modelo base Qwen3.5-0.8B-CoreML-4bit en traduccion bidireccional para tres pares de idiomas: ingles-polaco, polaco-ruso e ingles-ruso. Cada adaptador ocupa 43 MB y modifica directamente los codigos y escalas almacenados del modelo cuantizado, sin recuantizar, de modo que el modelo fusionado conserva tanto su tamano como su precision de 4 y 8 bits.

El objetivo es la traduccion en dispositivo de frases cortas cotidianas, con un coste de almacenamiento minimo adicional sobre un modelo de 0,8 mil millones de parametros. Segun las mediciones del autor sobre 1.024 frases de Tatoeba retenidas fuera del conjunto de entrenamiento, la puntuacion chrF media pasa de entre 37 y 63 sin adaptador a entre 65 y 78 con adaptador, segun la direccion de traduccion.

Es relevante ahora porque demuestra un patron practical de especializacion de modelos pequenos ya cuantizados mediante adaptadores que operan sobre los pesos enteros existentes, algo poco habitual frente a los flujos estandar de LoRA sobre pesos en punto flotante. La licencia Apache 2.0 y el formato Core ML lo orientan a aplicaciones nativas de Apple en el dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base transformer Qwen3.5 con adaptadores LoRA aplicados sobre pesos cuantizados; formato de inferencia Core ML |
| Parametros totales | No disponible de forma explicita; el modelo base es la variante de 0,8B de Qwen3.5 en 4 bits |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en 4 bits; adaptadores almacenados en 8 bits sobre los codigos y escalas del modelo cuantizado |
| Idiomas soportados | Ingles, polaco y ruso (pares en-en/pl, pl/ru, en/ru en ambos sentidos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML; adaptadores en fichero `.adapter` (cabecera `GLA1`, longitud uint32, cabecera JSON y numeros); directorio `program/` con el modelo compilado sin pesos |
| Tamano del repositorio | 0,1 GB |
| Pipeline | translation |
| Libreria | coreml |
| Dataset | Helsinki-NLP/tatoeba |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5 en su variante de 0,8 mil millones de parametros convertida a Core ML y cuantizada a 4 bits. Sobre el se aplican adaptadores de tipo LoRA, uno por par de idiomas (`en-pl.adapter`, `pl-ru.adapter`, `en-ru.adapter`), que traducen en ambos sentidos con la misma pieza. La innovacion tecnica del formato es que el adaptador no se fusiona con una recuantizacion posterior: cambia los codigos almacenados y las escalas del modelo cuantizado, de modo que el modelo resultante mantiene el tamano original y no se redondea una segunda vez.

El fichero `.adapter` tiene una estructura definida: los bytes `GLA1`, la longitud de la cabecera en uint32, una cabecera JSON y, a continuacion, los numeros. Para cada capa la cabecera indica las posiciones de sus codigos y escalas en `weight.bin`, los bits, filas y columnas, y las posiciones de `a`, `b`, `sa` y `sb` detras de la cabecera como triples `[place, count, length]`, con `count` escalas en float16 seguidas de `count` x `length` codigos int8. El ajuste de codigos aplica un desplazamiento pseudoaleatorio y termino aditivo `(b a) / scale` con clamp y redondeo, y el ajuste de escala multiplica por `exp(sb sa)` en float16, compartiendo una escala cada 64 pesos de una fila. Los codigos de 4 bits se almacenan dos por byte, el primero en la mitad inferior.

Los datos de entrenamiento proceden de frases de Tatoeba (CC BY 2.0) y de traducciones de frases de Tatoeba al polaco generadas por Bielik-11B-v3.2 (Apache 2.0) y OPUS-MT (CC BY 4.0). No se indica el numero total de pares ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Traduccion bidireccional en dispositivo para los pares ingles-polaco, polaco-ruso e ingles-ruso.
- Ejecucion sobre Core ML cuantizado a 4 bits en el dispositivo, sin requisitos de servidor.
- Instalacion ligera: cada adaptador ocupa 43 MB sobre el modelo base ya cuantizado.
- Plantilla de chat de Qwen con modo de razonamiento desactivado; la instruccion es del tipo `Translate to Polish: <text>`, con `English` y `Russian` como destinos alternativos.
- Fusion no destructiva: el modelo conserva su tamano y su cuantizacion de 4 y 8 bits tras aplicar el adaptador.
- No se documentan capacidades de generacion general, razonamiento, codigo, tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Traduccion en dispositivo de accesos rapidos: una aplicacion de notas o mensajeria puede traducir frases cortas entre ingles, polaco y ruso sin salir al servidor, usando el adaptador de 43 MB correspondiente al par de idiomas.
- Traduccion de mensajes de interfaz y notificaciones: el modelo puede integrarse en apps nativas de Apple para traducir cadenas breves de UI o notificaciones push en tiempo real, ya que el coste adicional por par de idiomas es minimo.
- Asistente de conversacion multilingue local: para turnos cortos de chat con usuarios polacos o rusos, el adaptador permite respuestas traducidas localmente sin exponer el texto a terceros.
- Evaluacion de calidad de traducciones automaticas: el formato de adaptador y las puntuaciones chrF permiten experimentar con ajustes de codigos y escalas para investigar tecnicas de cuantizacion y fusion en modelos pequenos.
- Aplicaciones offline en dispositivos de recursos limitados: al estar el modelo base en 4 bits y el adaptador en 8 bits sobre los codigos, cabe en dispositivos sin GPU dedicada para frases cotidianas.
- Prototipado de pipelines de traduccion personalizados: un desarrollador puede sustituir o combinar adaptadores por par de idiomas manteniendo el mismo modelo base y el mismo directorio `program/`.

## Benchmarks y rendimiento

Puntuacion chrF media por frase sobre 1.024 frases de Tatoeba por par (512 en cada sentido), retenidas fuera de los pares de entrenamiento, con incertidumbre aproximada de ±2. Medida en PyTorch con los pesos fusionados de 4 bits antes de almacenar el adaptador en 8 bits; para ingles-polaco el modelo Core ML final dio 65 y 72.

| Direccion | Sin adaptador | Con adaptador |
|---|---:|---:|
| Ingles a polaco | 37 | 65 |
| Polaco a ingles | 46 | 73 |
| Ruso a polaco | 40 | 71 |
| Polaco a ruso | 48 | 71 |
| Ingles a ruso | 48 | 73 |
| Ruso a ingles | 63 | 78 |

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona una cifra explicita; el modelo base esta en 4 bits sobre 0,8 mil millones de parametros y el adaptador ocupa 43 MB por par de idiomas, lo que sugiere un perfil de memoria de gama baja, pero el dato concreto no esta publicado.
- GPU recomendadas: no disponible. El pipeline declarado es Core ML, orientado a inferencia en dispositivo en hardware Apple.
- Cabe en GPU de consumo: no disponible de forma explicita; el diseno on-device y el formato Core ML indican compatibilidad con dispositivos Apple, pero no se detallan modelos concretos.
- Opciones de despliegue: Core ML como libreria declarada, con el directorio `program/` compilado y el `weight.bin` del modelo base en `program/weights/`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| azemel/Qwen3.5-0.8B-translation-adapters | Base 0,8B (4 bits) + adaptador 43 MB | No disponible | Traduccion en/pl/ru en dispositivo (Core ML) | Apache 2.0 | Hugging Face |
| OPUS-MT (Helsinki-NLP) para pares eslavos | No disponible | No disponible | Traduccion neuronal dedicada | CC BY 4.0 | Hugging Face |
| Bielik-11B-v3.2-Instruct | 11B | No disponible | Modelo instructivo en polaco; usado para generar datos | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B-CoreML-4bit | 0,8B (4 bits) | No disponible | Modelo base generalista sin adaptador | No disponible en la informacion analizada | Hugging Face |

No se dispone de datos comparativos de benchmarks frente a OPUS-MT o Bielik en la informacion proporcionada; la unica comparacion disponible es la del propio modelo base con y sin adaptador.

## Limitaciones y advertencias

- Sigue cometiendo errores gramaticales y a veces inventa palabras, especialmente en polaco.
- No se han validado textos largos ni dominios especializados; el modelo esta pensado para frases cortas cotidianas.
- Parte de los pares de entrenamiento fue traducida por un modelo que puede haber visto Tatoeba, por lo que las cifras de calidad pueden ser algo optimistas.
- El aviso del autor indica que no esta afiliado ni respaldado por el equipo de Qwen.
- La licencia Apache 2.0 del repositorio permite uso comercial, pero los datos de Tatoeba (CC BY 2.0) y OPUS-MT (CC BY 4.0) imponen requisitos de atribucion.
- No hay informacion sobre sesgos, riesgos de alucinacion en dominios no verificados ni longitud de contexto maxima.
- El modelo depende de la infraestructura Core ML y del formato `.adapter` especifico; no hay rutas de despliegue documentadas para otros runtimes.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/azemel/Qwen3.5-0.8B-translation-adapters
- Modelo base: https://huggingface.co/azemel/Qwen3.5-0.8B-CoreML-4bit
- Dataset: https://huggingface.co/datasets/Helsinki-NLP/tatoeba
- Tatoeba: https://tatoeba.org
- Bielik-11B-v3.2-Instruct: https://huggingface.co/speakleash/Bielik-11B-v3.2-Instruct
- OPUS-MT: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-zle-zlw
