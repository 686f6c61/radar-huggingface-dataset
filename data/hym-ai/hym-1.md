# hym-ai/hym-1

## Resumen

hym-1 es un modelo de generacion de texto publicado por hym-ai, orientado al persian (farsi) con soporte de ingles, y disenado explicitamente para flujos conversacionales, tool calling y voice agents. Se distribuye en formatos safetensors y GGUF, lo que permite tanto inferencia en servidores como despliegue local mediante llama.cpp. Deriva de Dibachain/Diba-Base, segun los metadatos de la model card.

El modelo es relevante porque cubre un nicho poco atendido: modelos abiertos con licencia Apache 2.0 y soporte decente de persian, un idioma con escasa representacion en el ecosistema open source. Ademas, sus etiquetas declaran compatibilidad con endpoints y capacidades de function calling, lo que lo situa en la categoria de modelos para agentes conversacionales y automatizacion de llamadas.

La informacion publicada es escasa: no se detallan arquitectura concreta, numero de parametros, longitud de contexto ni datos de entrenamiento. El acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face. El tamano del repositorio es de 17.6 GB, dato que no debe usarse para inferir el numero de parametros ni la VRAM necesaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | persian (fa), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la informacion disponible. Los metadatos indican que el modelo es un text-generation model derivado de Dibachain/Diba-Base, con pesos en safetensors y conversiones a GGUF para llama.cpp, pero no se especifica si se trata de un transformer denso, un MoE, un modelo hibrido o una arquitectura propietaria.

Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La etiqueta "mansouri" aparece en los tags sin explicacion adicional, y no se detalla que innovacion tecnica aporta. Cualquier caracterizacion de la arquitectura o del entrenamiento seria especulativa y no se incluye.

## Capacidades

- Generacion de texto con soporte conversacional multi-turno, segun la etiqueta "conversational".
- Tool calling / function calling, declarado en los tags del modelo.
- Orientacion a voice agents, es decir, integracion en pipelines de voz con reconocimiento y sintesis externos.
- Soporte de ingles y persian (farsi) como idiomas declarados.
- Compatibilidad con endpoints, lo que sugiere despliegue mediante APIs compatibles con el formato estandar de Hugging Face.
- Compatibilidad con llama.cpp mediante pesos GGUF para inferencia local.
- No se declaran capacidades de vision, audio nativo, matematicas avanzadas ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Atencion al cliente en persian: el modelo puede gestionar conversaciones multi-turno en farsi e ingles, lo que cubre mercados donde el persian es la lengua principal y el soporte bilingue es un requisito habitual.
- Agentes de voz para telefonia: combinado con un ASR y un TTS externos, el soporte de tool calling permite consultar sistemas de reservas, estado de pedidos o bases de conocimiento durante una llamada.
- Automatizacion de tareas con function calling: integracion en orquestadores de agentes para invocar APIs, lanzar consultas a bases de datos o encadenar pasos con estado.
- Asistentes internos bilingues para equipos que operan en persian e ingles, con despliegue via llama.cpp en infraestructura propia.
- Prototipado rapido de chatbots sobre la API de Hugging Face o endpoints compatibles, aprovechando la etiqueta endpoints_compatible.
- Traduccion y reformulacion asistida ingles-persian en flujos de documentacion o soporte, siempre con revision humana dado que no hay benchmarks publicados.
- Generacion de respuestas en entornos con requisitos de licencia permisiva, al estar bajo Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; no se han publicado el numero de parametros ni las variantes de cuantizacion concretas.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no se puede determinar con los datos proporcionados. El tamano del repositorio (17.6 GB) incluye pesos y conversiones y no debe usarse para estimar VRAM.
- Opciones de despliegue: llama.cpp (por los pesos GGUF), endpoints compatibles de Hugging Face y, presumiblemente, cualquier runtime que cargue safetensors (vLLM, TGI), aunque no se confirma en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hym-1 | no disponible | no disponible | fa, en | Apache 2.0 | Gated en Hugging Face |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para identificar alternativas comparables con datos verificables. No se listan modelos de la misma categoria para no introducir datos no contrastados.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card publicada no documenta evaluaciones de sesgo ni de seguridad.
- Riesgo de alucinacion: no cuantificado. Al no haber benchmarks ni evaluaciones publicadas, el riesgo debe asumirse como el de un modelo sin validacion externa.
- Cobertura de idiomas limitada a persian e ingles; no se declara soporte de castellano ni de otros idiomas europeos.
- Longitud de contexto desconocida, lo que impide planificar tareas de documento largo o conversaciones extensas.
- Licencia Apache 2.0 permisiva para uso comercial, pero el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face, lo que anade un paso operativo antes de su uso en produccion.
- Ausencia total de benchmarks: no hay evidencia publicada de calidad en tool calling, matematicas, codigo o generacion en persian.
- Repositorio con muy poca traccion (5 descargas, 0 likes en el momento de la consulta) y creado pocos dias antes de la ficha: el soporte y la evolucion futura no estan garantizados.
- Los metadatos indican que el recuento de parametros no esta verificado; no debe inferirse tamano de pesos ni requisitos de VRAM a partir de la ficha de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/hym-ai/hym-1
- Modelo base: https://huggingface.co/Dibachain/Diba-Base
- Modelo base (cuantizado): https://huggingface.co/Dibachain/Diba-Base (referencia en metadatos como base_model:quantized)
