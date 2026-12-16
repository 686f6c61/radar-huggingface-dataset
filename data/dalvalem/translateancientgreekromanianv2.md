# dalvalem/translateancientgreekromanianv2

## Resumen

`dalvalem/translateancientgreekromanianv2` es un modelo de traduccion especializado en el par griego antiguo (codigo `grc`) a rumano (codigo `ro`), desarrollado por el usuario dalvalem como un fine-tune LoRA de `google/translategemma-27b-it`. Esta orientado a textos biblicos, patristicos y actas conciliares, un dominio donde los traductores generalistas suelen fallar por la rareza del griego antiguo y la escasez de corpus paralelos de calidad.

Se trata de la version 2 del modelo `dalvalem/translateancientgreekromanian`, con el mismo entrenamiento pero sobre un conjunto de datos corregido en el que se realinearon o eliminaron pares griego-rumano desalineados procedentes de actas conciliares y libros bilingues. El modelo tiene 27.009.346.304 parametros (aproximadamente 27B), se distribuye en formato GGUF cuantizado para Ollama y ocupa un repositorio de 90,5 GB.

Su relevancia radica en que mejora de forma sustancial al modelo base en traduccion de griego antiguo a rumano: en el conjunto de test sin solapamiento con el entrenamiento pasa de 44,19 a 62,82 chrF++, y en textos patristicos separados de 44,25 a 68,33 chrF++. Es un caso claro de especializacion vertical sobre un modelo fundacional grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/translategemma-27b-it) |
| Parametros totales | 27.009.346.304 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (GGUF) |
| Idiomas soportados | griego antiguo (grc), rumano (ro) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (para Ollama) |

## Arquitectura y entrenamiento

El modelo es un fine-tune LoRA de rango 32 sobre `google/translategemma-27b-it`, fusionado y posteriormente cuantizado a GGUF para su uso con Ollama. El entrenamiento consistio en 2 pasadas sobre 12.920 pares griego-rumano con una tasa de aprendizaje de 0,0001. No se detalla en la informacion disponible la arquitectura interna del modelo base (tipo de transformer, atencion, posicionamiento, etc.), mas alla de que pertenece a la familia TranslateGemma de Google.

La innovacion principal de esta version 2 respecto a la version 1 es la correccion del dataset: los pares griego-rumano desalineados procedentes de actas conciliares y libros bilingues se realinearon o se eliminaron. Esto reduce de forma notable la tendencia del modelo a inventar contenido en textos de actas conciliares (de 48 fragmentos con numeros de parrafo inventados en la v1 a 6 en la v2, frente a 2 del modelo base). Parte de los textos griegos de entrenamiento provienen de OCR y contienen acentos o espiritus incorrectos, lo que introduce ruido en el corpus.

## Capacidades

- Traduccion unidireccional de griego antiguo a rumano, orientada a textos biblicos, patristicos y actas conciliares.
- Traduccion por mensaje: cada mensaje se traduce de forma independiente, sin instrucciones adicionales; los textos largos deben enviarse por parrafos.
- Interfaz conversacional compatible con endpoints (tag `conversational`), pensada para su uso a traves de Ollama.
- No se documentan capacidades de generacion general, codigo, matematicas, vision, tool calling ni agentes; el modelo esta especializado exclusivamente en traduccion.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Traduccion de textos patristicos para investigacion: el modelo traduce homilias y tratados de autores como Basilio, Gregorio Nacianceno, Maximo el Confesor o Palamas con una calidad muy superior al modelo base (68,33 chrF++ en el conjunto separado de estos autores), lo que lo hace util para investigadores que necesitan una primera version en rumano antes de la revision filologica.
- Digitalizacion de actas conciliares: permite obtener borradores de traduccion de actas como las de Calcedonia, con la advertencia de revisar manualmente los fragmentos donde puedan aparecer numeros de parrafo inventados.
- Apoyo a la docencia de griego antiguo: sirve para generar traducciones de referencia de pasajes biblicos o patristicos en rumano para estudiantes, siempre como borrador sujeto a revision.
- Preprocesado de corpus para estudios filologicos: al traducir por parrafos y de forma independiente por mensaje, se puede integrar en un pipeline que procese lotes de textos griegos y genere versiones en rumano para analisis comparativo o busqueda semantica.
- Edicion de libros bilingues: el modelo puede acelerar la produccion de ediciones griego-rumano de textos clasicos y patristicos, reduciendo el trabajo inicial de traduccion que despues revisa un editor humano.
- Prototipado de herramientas de traduccion especializada: al estar disponible en GGUF y Ollama, se puede desplegar localmente en un equipo con 24 GB de memoria (Q4_K_M) o 40 GB (Q8_0) para experimentar con flujos de traduccion asistida sin depender de servicios en la nube.

## Benchmarks y rendimiento

Resultados en chrF++ (mayor es mejor), medidos antes de la cuantizacion y con el mismo prompt para todos los modelos:

| Conjunto | Pares | TranslateGemma 27B | Version 1 | Version 2 (este modelo) |
|---|---|---|---|---|
| Test, textos sin solapamiento con entrenamiento | 147 | 44,19 | 61,66 | 62,82 |
| Test, textos parcialmente presentes en entrenamiento | 22 | 49,77 | 79,62 | 79,90 |
| San Basilio, Gregorio Teologo, Maximo, Palamas (separados) | 160 | 44,25 | 68,38 | 68,33 |

## Requisitos de hardware

- VRAM/memoria estimada: al menos 24 GB de memoria del sistema para la variante Q4_K_M y al menos 40 GB para Q8_0, segun indica el autor en las instrucciones de instalacion para Windows.
- GPU recomendadas: no se especifican modelos concretos; por el tamano (27B) y las cuantizaciones, se requiere una GPU con 24 GB o mas de VRAM (por ejemplo, RTX 3090/4090 para Q4_K_M) o una A100/H100 para mayor holgura y precision con Q8_0.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o mas con la cuantizacion Q4_K_M.
- Opciones de despliegue: Ollama (comando `ollama run hf.co/dalvalem/translateancientgreekromanianv2:Q4_K_M`), con archivos GGUF; el autor proporciona archivos ZIP con instalador para Windows (`INSTALEAZA.bat`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (chrF++ en test sin solapamiento) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dalvalem/translateancientgreekromanianv2 | 27B | no disponible | 62,82 | Gemma Terms of Use | GGUF / Ollama |
| dalvalem/translateancientgreekromanian (v1) | 27B | no disponible | 61,66 | Gemma Terms of Use | GGUF / Ollama |
| google/translategemma-27b-it (base) | 27B | no disponible | 44,19 | Gemma Terms of Use | modelo base de Google |

No se dispone de datos de otros modelos comparables de traduccion griego antiguo-rumano en la informacion proporcionada.

## Limitaciones y advertencias

- Las traducciones pueden contener errores de sentido y deben revisarse antes de su publicacion.
- El modelo esta entrenado unicamente en la direccion griego a rumano; no se documenta la direccion inversa.
- Riesgo de contenido inventado en actas conciliares (ACO): en 60 fragmentos de las actas de Calcedonia, la traduccion incluyo numeros de parrafo ausentes del texto griego en 6 casos (frente a 48 en la version 1 y 2 en el modelo base). Conviene verificar estas traducciones antes de usarlas.
- La variante Q4 puede entrar ocasionalmente en repeticion (la misma frase indefinidamente); como mitigacion, el autor recomienda detener con Ctrl+C y dividir el texto en fragmentos mas cortos o usar Q8.
- Parte de los textos griegos de entrenamiento provienen de OCR con acentos o espiritus incorrectos, lo que puede afectar a la calidad en entradas con diacriticos.
- Restricciones de licencia: los pesos derivan de Google TranslateGemma y estan sujetos a los Gemma Terms of Use, incluida la seccion 3.2 sobre restricciones de uso; los pesos fueron modificados respecto al original `google/translategemma-27b-it`.
- No se documentan sesgos especificos, pero al ser un modelo de traduccion especializado en textos religiosos antiguos, su dominio queda acotado a ese tipo de contenido.

## Enlaces

- Hugging Face: https://huggingface.co/dalvalem/translateancientgreekromanianv2
- Version 1 del modelo: https://huggingface.co/dalvalem/translateancientgreekromanian
- Modelo base: https://huggingface.co/google/translategemma-27b-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Archivo Q4_K_M para Windows: https://huggingface.co/dalvalem/translateancientgreekromanianv2/resolve/main/translateancientgreekromanianv2-ollama-Q4_K_M.zip
- Archivo Q8_0 para Windows: https://huggingface.co/dalvalem/translateancientgreekromanianv2/resolve/main/translateancientgreekromanianv2-ollama-Q8_0.zip
