# dalvalem/translateancientgreekromanian

## Resumen

translateancientgreekromanian es un modelo de traduccion especializado en el par griego antiguo (grc) a rumano (ro), desarrollado por el usuario dalvalem como un fine-tune LoRA de google/translategemma-27b-it. El modelo aborda un nicho concreto: la traduccion de textos griegos biblicos, patristicos y de actas conciliares a rumano, un dominio donde los modelos generalistas rinden de forma insuficiente. Se distribuye en formato GGUF cuantizado (Q4_K_M y Q8_0) para su uso directo con Ollama, lo que facilita el despliegue local sin necesidad de infraestructura de servidor.

El modelo parte de una arquitectura de 27.009.346.304 parametros (un transformer denso de la familia Gemma/TranslateGemma) y se ha adaptado mediante LoRA de rango 32 con 14.458 pares griego-rumano durante 2 epocas. La relevancia actual reside en que demuestra que un fine-tune ligero sobre un modelo base grande puede mejorar drasticamente la calidad en dominios especializados: segun el autor, el chrF++ pasa de 40,58 a 54,69 en un conjunto de test sin solapamiento con el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de google/translategemma-27b-it; arquitectura interna no detallada) |
| Parametros totales | 27.009.346.304 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q8_0 |
| Idiomas soportados | grc (griego antiguo), ro (rumano) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (distribucion via Ollama); pesos base en safetensors en el modelo original |

## Arquitectura y entrenamiento

El modelo es un fine-tune LoRA de rango 32 sobre google/translategemma-27b-it, un modelo de traduccion de la familia Gemma de Google. El entrenamiento se realizo durante 2 epocas sobre 14.458 pares de traduccion griego antiguo-rumano, con una tasa de aprendizaje de 0.0001. Tras el entrenamiento, el adaptador LoRA se fusiono con los pesos base y el resultado se cuantizo a GGUF para su distribucion en Ollama.

Una parte de los textos griegos de entrenamiento proviene de OCR y contiene acentos o espiritus incorrectos, lo que introduce ruido en el corpus. El autor no documenta el uso de RLHF ni DPO; se trata de un ajuste supervisado clasico sobre pares paralelos. No se especifica la composicion exacta del dataset mas alla de la mencion a textos biblicos, patristicos y actas conciliares (ACO).

## Capacidades

- Traduccion unidireccional de griego antiguo a rumano.
- Especializacion en registros biblicos, patristicos y de actas conciliares.
- Funcionamiento por mensajes independientes: cada mensaje se traduce de forma aislada, sin memoria entre turnos.
- Soporte de conversacion basica (tag conversational) y compatibilidad con endpoints.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- No soporta vision, audio ni modo de pensamiento.
- No es multilingue fuera del par grc-ro.

## Casos de uso

- Traduccion de textos patristicos para investigacion teologica: el modelo puede traducir pasajes de autores como Basilio, Gregorio Nacianceno, Maximo el Confesor o Palamas a rumano, con una mejora de chrF++ de 44,25 a 68,38 frente al modelo base en el conjunto de evaluacion del autor.
- Digitalizacion de fondos editoriales rumanos: editoriales o bibliotecas digitales pueden procesar corpus griegos antiguos por parrafos para generar borradores de traduccion que luego revisa un filologo.
- Apoyo a la docencia universitaria: estudiantes de filologia griega o teologia pueden obtener traducciones de referencia rapidas de fragmentos concretos antes de trabajar sobre el texto original.
- Traduccion de actas conciliares con supervision humana: aunque el autor advierte de riesgo de invencion en actas del concilio de Calcedonia (ACO II-1-1), el modelo puede usarse como primera pasada en otros volumenes ACO con revision frase a frase.
- Procesamiento por lotes en local: al distribuirse como GGUF para Ollama, un investigador puede lanzar traducciones masivas en su propia maquina sin enviar textos a servicios en la nube, algo relevante para material con derechos editoriales.
- Creacion de corpus paralelos griego-rumano: el modelo puede generar traducciones candidatas que, tras validacion, alimenten nuevos datasets de entrenamiento o recursos lexicograficos.

## Benchmarks y rendimiento

Resultados en chrF++ (mayor es mejor), medidos antes de la cuantizacion y con el mismo prompt para ambos modelos:

| Conjunto | Pares | TranslateGemma 27B | Este modelo |
|---|---|---|---|
| Sf. Vasile, Grigorie Teologul, Maxim, Palama (separados) | 160 | 44,25 | 68,38 |
| Test sin solapamiento con entrenamiento | 191 | 40,58 | 54,69 |
| Test parcialmente presente en entrenamiento | 26 | 48,19 | 75,38 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica al menos 24 GB de memoria para la variante Q4_K_M y al menos 40 GB para Q8_0.
- GPU recomendadas: no especificadas por el autor; por tamano (27B), encajan A100 40GB/80GB, H100, L40S o RTX 6000 Ada para Q8_0, y RTX 4090 (24 GB) o RTX 3090 (24 GB) para Q4_K_M.
- No cabe en GPUs consumer de gama media (16 GB o menos) sin offloading a RAM del sistema.
- Opciones de despliegue: Ollama (soporte oficial documentado por el autor), llama.cpp y cualquier runtime compatible con GGUF; el modelo declara endpoints_compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translateancientgreekromanian | 27,0B | no disponible | Traduccion grc -> ro | Gemma | GGUF en HF y Ollama |
| google/translategemma-27b-it | 27,0B | no disponible | Traduccion general multilingue | Gemma | HF |
| Modelos NMT clasicos grc -> ro | no disponible | no disponible | Traduccion especializada | variable | no disponible |

No se dispone de datos sobre otros modelos comparables de traduccion griego antiguo-rumano en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo traduce en direccion griego antiguo -> rumano; no soporta la direccion inversa.
- Riesgo de invencion de pasajes: en actas conciliares (ACO), especialmente el concilio de Calcedonia (ACO II-1-1), el modelo puede inventar replicas que no existen en el texto griego; segun el autor, los numeros de parrafo no coincidian con la fuente en 7 de 10 textos de test. La causa apuntada son pares griego-rumano desalineados en el entrenamiento.
- La variante Q4_K_M puede entrar ocasionalmente en bucles de repeticion; el autor recomienda usar Q8_0 o dividir el texto en fragmentos mas cortos.
- Parte del corpus de entrenamiento proviene de OCR con acentos y espiritus erroneos, lo que puede degradar la calidad en entradas con ortografia griega correcta.
- Las traducciones deben revisarse antes de su publicacion.
- Licencia Gemma: sujeta a los Gemma Terms of Use, con restricciones de uso en la seccion 3.2; los pesos modificados requieren atender al NOTICE y a GEMMA_TERMS.txt.
- No se documenta la longitud de contexto soportada, lo que dificulta planificar el procesamiento de textos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dalvalem/translateancientgreekromanian
- Modelo base: https://huggingface.co/google/translategemma-27b-it
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
- Archivo Q4_K_M para Ollama: https://huggingface.co/dalvalem/translateancientgreekromanian/resolve/main/translateancientgreekromanian-ollama-Q4_K_M.zip
- Archivo Q8_0 para Ollama: https://huggingface.co/dalvalem/translateancientgreekromanian/resolve/main/translateancientgreekromanian-ollama-Q8_0.zip
