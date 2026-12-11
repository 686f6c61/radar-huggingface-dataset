# junmo-k/valen-2b-ane

## Resumen

Valen-2B-ANE es un paquete de codigo fuente portable que permite ejecutar el modelo Valen-Decision-1.5-2B (2B parametros, licencia Apache-2.0) directamente sobre la Apple Neural Engine (ANE) en Macs con Apple Silicon. Lo publica el desarrollador junmo-k dentro del proyecto ANERun, y su proposito no es ofrecer un modelo nuevo, sino una conversion optimizada del checkpoint original para inferencia local acelerada por hardware neuronal de Apple. El modelo subyacente es un modelo de decision multimodal (texto e imagen) construido sobre una base Qwen3.5-2B.

La relevancia del paquete es practica: demuestra que un modelo de 2B parametros con capacidad multimodal puede desplegarse en hardware de consumo Apple con latencias de milisegundos. Segun la model card, el instalador descarga unos 5,09 GB, compila los grafos para el dispositivo y verifica la colocacion en la ANE. Las latencias en caliente reportadas son de 109 ms (Mac Studio M5 Ultra) y 164 ms (Mac mini M4) para entradas cortas, y de 1,29 s y 1,90 s respectivamente para entradas largas de hasta 3.105 tokens.

La ficha se centra en lo que la informacion disponible permite afirmar: el paquete de conversion, sus requisitos de instalacion, su fidelidad numerica frente al modelo original en FP32 y sus objetivos de hardware cualificados. Los datos sobre entrenamiento, dataset, benchmarks academicos y capacidades detalladas del modelo base no estan disponibles en la informacion proporcionada y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base construido sobre Qwen3.5-2B; paquete de conversion para Apple Neural Engine) |
| Parametros totales | 2B (segun nombre del modelo y modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona entradas de hasta 3.105 tokens en el conjunto de prueba) |
| Tipos de cuantizacion | no disponible (el paquete compila grafos para ANE; la comparacion de referencia se hace contra el original en FP32) |
| Idiomas soportados | no disponible (el conjunto de prueba incluye 22 entradas en ingles y 22 en coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | paquete de codigo fuente portable para ANERun (grafos compilados para ANE); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base Valen-Decision-1.5-2B ni su proceso de entrenamiento. Lo unico documentado es que se trata de un modelo de decision multimodal (texto e imagen) y que su base es Qwen3.5-2B, con licencia Apache-2.0. No hay datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas del modelo original.

Lo que si esta documentado con detalle es la conversion: el paquete se genero a partir del commit 1b89060 del repositorio Valen-Team/Valen-Decision-1.5-2B, se compila para la Apple Neural Engine mediante ANERun 0.3.6 o superior, y el instalador verifica la colocacion en la ANE y valida las respuestas contra el modelo original en FP32 sobre CPU antes de activar el paquete. La validacion cubre 44 entradas cortas (22 en ingles, 22 en coreano, preguntas de eleccion y si/no), 8 entradas largas de 622 a 3.105 tokens y una imagen de 256x256.

## Capacidades

- Decision multimodal: el modelo base procesa texto e imagen; la model card lo describe como "decision-model" con decisiones de texto e imagen.
- Preguntas de eleccion y si/no: el conjunto de validacion incluye preguntas de eleccion multiple y de si/no, lo que sugiere capacidad de clasificacion y decision estructurada.
- Procesamiento de contexto medio: se han validado entradas de hasta 3.105 tokens.
- Multilingue limitado documentado: ingles y coreano en el conjunto de prueba; no se especifica cobertura adicional.
- Inferencia local en Apple Silicon: ejecucion sobre la Neural Engine con el runtime ANERun.
- Tool calling, function calling, agentes, modo thinking, vision avanzada o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Clasificacion y decision local en macOS: el modelo puede integrarse en aplicaciones nativas de Apple Silicon para responder preguntas de eleccion multiple o si/no con latencias de 109 a 164 ms en entradas cortas, sin depender de la nube.
- Procesamiento de imagenes en el dispositivo: con una imagen de 256x256 validada a 235 ms en Mac Studio y 330 ms en M4, es adecuado para tareas de decision sobre capturas, documentos escaneados o miniaturas en flujos locales.
- Asistentes de escritorio con privacidad estricta: al ejecutarse en la ANE sin salida a red, encaja en escenarios donde los datos no pueden salir del equipo (sanidad, legal, finanzas personales).
- Enrutamiento y triaje de documentos: entradas de hasta 3.105 tokens procesadas en 1,29 s (Mac Studio) permiten clasificar correos, tickets o fragmentos de texto en pipelines locales.
- Prototipado rapido de modelos multimodales en Mac: el paquete permite a desarrolladores evaluar un modelo de decision de 2B en hardware Apple sin montar infraestructura GPU.
- Aplicaciones offline en portatiles y equipos de sobremesa Apple: la instalacion via `anerun models install --model valen-2b` y el servidor local con `anerun serve` facilitan desplegar el modelo en herramientas internas.
- Validacion de fidelidad numerica en pipelines de conversion: util como referencia para equipos que conviertan otros modelos a ANE, dado el protocolo de comparacion contra FP32 documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si incluye una comparacion de fidelidad frente al checkpoint original en FP32 sobre CPU:

| Entradas | Respuestas coincidentes | Mediana (dif. abs. prob.) | Percentil 90 | Maximo | Latencia en caliente (Mac Studio / M4) |
|---|---:|---:|---:|---:|---:|
| 44 cortas | 43/44 | 0,00044 | 0,0017 | 0,0046 | 109 / 164 ms |
| 8 largas | 8/8 | 0,00097 | 0,0030 | 0,0030 | 1,29 / 1,90 s |
| 1 imagen (256x256) | 1/1 | no disponible | no disponible | 0,00027 | 235 / 330 ms |

La unica respuesta discrepante corresponde a un empate tecnico en el modelo original (0,4614 frente a 0,4607 entre las dos mejores candidatas). La tabla mide la mayor diferencia absoluta en probabilidad de candidato por entrada; ambos Macs dieron diferencias identicas.

## Requisitos de hardware

- Objetivos cualificados: Mac mini M4 (identificador `h16g`) y Mac Studio M5 Ultra (identificador `h17d`), probados con macOS 27.0.1, Xcode 27 y el Metal Toolchain.
- Instalacion: descarga de aproximadamente 5,09 GB; se necesita espacio adicional en disco para los activos derivados y la cache nativa. Tiempo de instalacion de 1.134 segundos en el Mac Studio y de 25 minutos en el M4.
- Compatibilidad ampliada: ANERun 0.3.7 o superior instala el paquete en cualquier Mac con Apple Silicon y macOS 27; en chips no verificados (M4 Pro, M4 Max, M5, M5 Pro, M5 Max, M1 a M3) el instalador imprime un enlace a un informe de chip preconfigurado.
- Runtime: ANERun 0.3.6 o superior (con el perfil `valen-2b`); instalacion con `anerun models install --model valen-2b` y servidor con `anerun serve --model valen-2b`.
- VRAM: no aplica en el sentido tradicional; el modelo se ejecuta en la Neural Engine con memoria unificada del SoC. No se especifica el consumo de memoria.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este paquete, que esta disenado exclusivamente para Apple Silicon y ANE.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles para este paquete; el unico runtime documentado es ANERun.
- Latencia y throughput: latencias en caliente de 109 ms (cortas), 1,29 s (largas) y 235 ms (imagen) en Mac Studio M5 Ultra; 164 ms, 1,90 s y 330 ms en Mac mini M4. No se documenta throughput agregado.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (modelos de decision multimodales de 2B convertidos a Apple Neural Engine) ni datos de rendimiento de alternativas que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Cobertura de validacion reducida: el conjunto de prueba tiene 44 entradas cortas, 8 largas y una sola imagen; no constituye una evaluacion exhaustiva de calidad.
- Idiomas documentados limitados a ingles y coreano en las pruebas; el soporte real de otros idiomas no esta verificado.
- Hardware restringido: solo dos chips estan cualificados (M4 base y M5 Ultra); en el resto de Apple Silicon la instalacion funciona pero no esta verificada, y en hardware no Apple no es compatible.
- Dependencia de versiones concretas: requiere macOS 27, Xcode 27, Metal Toolchain y ANERun 0.3.6 o superior; cambios de version pueden romper la instalacion.
- Tiempo y espacio de instalacion considerables: 25 minutos en M4 y 5,09 GB de descarga, mas activos derivados y cache.
- Una respuesta discrepante frente al original en el conjunto corto, aunque se trata de un empate tecnico en el modelo de referencia.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; deben evaluarse de forma independiente antes de uso en produccion.
- Licencia Apache-2.0 permisiva para uso comercial, pero el paquete conserva la licencia y el aviso del modelo upstream; conviene revisar el NOTICE de la conversion.
- No se documentan capacidades de tool calling, agentes ni modo thinking; no deben asumirse en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/junmo-k/valen-2b-ane
- Modelo base: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B
- Commit del modelo base usado en la conversion: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B/tree/1b890606578ba0f40bb70ed46891ab65f778e76d
- Proyecto ANERun: https://github.com/junmo-kim/ANERun
- Licencia del paquete: https://huggingface.co/junmo-k/valen-2b-ane/blob/main/LICENSE
- Aviso de conversion: https://huggingface.co/junmo-k/valen-2b-ane/blob/main/NOTICE
