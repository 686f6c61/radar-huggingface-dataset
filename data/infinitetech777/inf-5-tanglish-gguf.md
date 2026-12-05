# infinitetech777/INF-5-Tanglish-GGUF

## Resumen

INF-5-Tanglish-GGUF es un modelo de lenguaje conversacional publicado por infinitetech777 (Infinite Tech Private Limited) en formato GGUF, con aproximadamente 1.720 millones de parámetros en pesos safetensors y un repositorio de 2,1 GB. Según su model card, forma parte de la serie INF de modelos "on-device" de la compañía, diseñados específicamente para que la aplicación Infinite los descargue y ejecute en los dispositivos de sus usuarios.

El modelo está orientado a conversación en tanglish (mezcla de tamil e inglés), aunque la model card no documenta explícitamente los idiomas soportados ni la composición del dataset de entrenamiento. La información pública disponible es muy limitada: no se especifican arquitectura, longitud de contexto, proceso de entrenamiento ni resultados de benchmarks.

Su relevancia actual es reducida fuera del ecosistema de la aplicación propietaria. La licencia "infinite-tech-use-only" restringe explícitamente cualquier uso, redistribución o trabajo derivado distinto de la descarga por parte de la app Infinite, lo que limita su utilidad para desarrolladores e investigadores externos. Aun así, se documenta aquí por su interés como ejemplo de modelo pequeño cuantizado para despliegue en dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.720.574.976 (~1,72 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo es GGUF; no se detallan los niveles incluidos) |
| Idiomas soportados | no disponibles (el nombre sugiere tanglish: tamil e ingles) |
| Licencia | infinite-tech-use-only (propietaria, uso restringido) |
| Formato de pesos | GGUF (repo); recuento de parametros a partir de safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo (transformer, MoE, SSM u otra), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card unicamente indica que los pesos son propiedad de Infinite Tech Private Limited y que se publican exclusivamente para que la aplicacion Infinite los descargue.

El unico dato tecnico verificable es el recuento de parametros (1.720.574.976) y el formato de publicacion (GGUF), lo que sugiere una orientacion a inferencia eficiente en dispositivos de gama baja o movil. No hay informacion sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del repositorio.
- Uso previsto en tanglish (tamil e ingles mezclados), a partir del nombre del modelo; no confirmado en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere que puede servirse mediante infraestructura compatible con la API de inferencia de Hugging Face.

## Casos de uso

- Asistente conversacional dentro de la app Infinite: el modelo esta publicado para que la aplicacion propietaria lo descargue y lo ejecute localmente en el dispositivo del usuario, ofreciendo conversacion sin depender de la nube.
- Chat en tanglish para usuarios tamilhablantes: por su nombre y proposito, encaja en escenarios de conversacion cotidiana donde el usuario alterna tamil e ingles.
- Inferencia en dispositivo con recursos limitados: con ~1,72 B de parametros en GGUF, es viable en moviles y portatiles modestos mediante runners ligeros, reduciendo costes de servidor.
- Prototipado de asistentes regionales: util como referencia para equipos que quieran estudiar el comportamiento de un modelo pequeno especializado en code-switching tamil-ingles, siempre que se respete la licencia.
- Despliegue en entornos sin conectividad: al ejecutarse localmente, permite conversacion basica en escenarios de red intermitente o requisitos de privacidad estrictos.
- Evaluacion comparativa de modelos pequenos cuantizados: sirve como punto de comparacion en pruebas internas de latencia y calidad frente a otros modelos de ~2 B en GGUF, dentro de los limites de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; para un modelo de ~1,72 B en GGUF, las estimaciones habituales serian del orden de 1-1,2 GB en cuantizacion de 4 bits y 1,7-3,5 GB en 8 o 16 bits, aunque no hay confirmacion de los niveles incluidos en el repo.
- GPU recomendadas: no disponibles; por tamano, cabria esperar funcionamiento en GPUs consumer modestas (GTX 1650, RTX 3050 en adelante) y en CPU.
- Cabe en GPU consumer: probablemente si, dado el tamano, aunque no hay datos oficiales.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; vLLM y TGI no estan confirmados para este repositorio. La etiqueta "endpoints_compatible" apunta a inferencia gestionada compatible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| INF-5-Tanglish-GGUF | ~1,72 B | no disponible | infinite-tech-use-only (propietaria) | GGUF en Hugging Face, uso restringido |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens (version base) | Apache 2.0 | Abierto, multiples formatos |
| Llama 3.2-1B-Instruct | 1,2 B | 128.000 tokens | Llama 3.2 Community License | Abierto con restricciones |
| Gemma 2-2B | 2,6 B | 8.192 tokens | Gemma Terms of Use | Abierto con restricciones |

La comparacion con modelos abiertos de tamano similar es desfavorable en transparencia: los tres alternativos publican arquitectura, contexto, datos de entrenamiento y benchmarks, mientras que INF-5 no documenta ninguno de estos aspectos y su licencia impide el uso externo.

## Limitaciones y advertencias

- Licencia propietaria "infinite-tech-use-only": prohibido cualquier uso, redistribucion o trabajo derivado distinto de la descarga por la app Infinite; no es apta para uso comercial ni de investigacion por terceros.
- Ausencia total de documentacion tecnica: sin arquitectura, contexto, dataset ni proceso de alineacion, es imposible evaluar su calidad de forma rigurosa.
- Riesgo de alucinacion: no cuantificado; como modelo pequeno y conversacional, es probable que sea elevado, pero no hay datos.
- Idiomas no confirmados: el soporte de tanglish se infiere del nombre, no de la model card; el comportamiento fuera de ese dominio es desconocido.
- Sesgos conocidos: no documentados.
- Sin benchmarks publicados: no se puede comparar objetivamente con alternativas.
- Fecha de creacion futura en los metadatos (2026-11-10): conviene tratar los metadatos con cautela.
- Escaso respaldo de la comunidad: 162 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/infinitetech777/INF-5-Tanglish-GGUF
- Licencia (referenciada en el repo): LICENSE dentro del repositorio
- Paper, blog, repositorio de codigo o demo: no disponibles
