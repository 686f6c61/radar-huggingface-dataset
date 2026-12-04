# ankitsrhbtu/vaanisetu-edge-packs

## Resumen

VaaniSetu Edge Translation Packs es un conjunto de paquetes de traduccion offline cuantizados en formato CTranslate2 INT8, publicados por el repositorio `ankitsrhbtu/vaanisetu-edge-packs` bajo la organizacion Quantum Mind Network y con Ankit Srivastava como arquitecto principal. No se trata de un modelo unico entrenado desde cero, sino de un empaquetado de checkpoints destilados de AI4Bharat IndicTrans2 (variantes `indic-indic-dist-320M`, `en-indic-dist-200M` e `indic-en-dist-200M`) convertidos a CTranslate2 con cuantizacion INT8 para su ejecucion en dispositivos de borde.

El objetivo del proyecto es habilitar traduccion automatica neuronal completamente offline en escenarios de baja conectividad o con requisitos de privacidad estrictos, integrandose en la plataforma VaaniSetu (speech-to-speech). Los paquetes incluyen manifiestos SHA-256 para verificar la integridad de los pesos descargados. El repositorio ocupa 0,8 GB y combina componentes de traduccion textual con modulos de voz de terceros (IndicConformer, Mithi v1 Flash y Silero VAD) para la parte de reconocimiento y sintesis.

La relevancia actual reside en su enfoque edge-first: cuantizacion INT8, formato CTranslate2 optimizado para CPU y licencia MIT sobre los checkpoints IndicTrans2, lo que facilita su integracion en aplicaciones moviles, embebidas o de escritorio sin dependencia de APIs en la nube. No se han publicado resultados de benchmarks ni una ficha tecnica detallada de rendimiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (checkpoints IndicTrans2 destilados), empaquetados en CTranslate2 |
| Parametros totales | 320M (indic-indic-dist-320M), 200M (en-indic-dist-200M), 200M (indic-en-dist-200M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | no disponible (los checkpoints IndicTrans2 cubren lenguas indicas e ingles, pero la model card no enumera el conjunto exacto) |
| Licencia | MIT (repo y checkpoints IndicTrans2); componentes de voz bajo Indic Open Model License v1.0, Apache-2.0 y MIT |
| Formato de pesos | CTranslate2 (INT8), con manifiestos SHA-256 |

## Arquitectura y entrenamiento

Los pesos subyacentes corresponden a checkpoints destilados de IndicTrans2, una familia de modelos transformer encoder-decoder orientados a traduccion entre lenguas indicas e ingles. La destilacion reduce el tamano (200M y 320M parametros) manteniendo el comportamiento de traduccion del modelo original, y la conversion a CTranslate2 con cuantizacion INT8 reduce el uso de memoria y acelera la inferencia en CPU. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

El empaquetado incorpora ademas componentes de voz para el pipeline speech-to-speech: Indic-Transcribe-core e Indic-Speak de Bodhan AI / AI4Bharat, IndicConformer para reconocimiento, Oomni Mithi v1 Flash y Silero VAD para deteccion de actividad de voz. La innovacion tecnica destacable es la combinacion de traduccion textual cuantizada con modulos de voz ligeros, todo verificable mediante hashes SHA-256, pensado para despliegue offline en dispositivos de borde. No se detalla si se emplea decodificacion especulativa ni tecnicas de atencion lineal.

## Capacidades

- Traduccion automatica neuronal offline entre lenguas indicas e ingles mediante los checkpoints IndicTrans2 destilados.
- Ejecucion en CPU y dispositivos de borde gracias a la cuantizacion INT8 y al runtime CTranslate2.
- Verificacion de integridad de pesos mediante manifiestos SHA-256.
- Componentes de voz: reconocimiento (IndicConformer), deteccion de actividad de voz (Silero VAD) y sintesis (Indic-Speak) para pipelines speech-to-speech.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al conjunto de lenguas cubiertas por IndicTrans2, no enumeradas en la informacion disponible.
- Capacidades especiales (thinking mode, vision, audio): audio de entrada y salida a traves de los componentes de voz; vision no disponible.

## Casos de uso

- Traduccion offline en zonas sin conectividad: el paquete INT8 puede ejecutarse en un portatil o dispositivo embebido para traducir texto entre lenguas indicas e ingles sin acceso a red, usando CTranslate2 sobre CPU.
- Aplicaciones de atencion ciudadana multilingue en administraciones locales: integracion del traductor destilado en formularios o chatbots presenciales para atender a hablantes de lenguas indicas sin enviar datos a la nube.
- Dispositivos de traduccion por voz para turismo: combinando IndicConformer, IndicTrans2 y Indic-Speak se puede construir un pipeline speech-to-speech que traduzca conversaciones cara a cara en entornos con conectividad intermitente.
- Despliegue en hardware de bajo consumo: la cuantizacion INT8 y los tamanos de 200M-320M permiten ejecutar el modelo en Raspberry Pi o moviles de gama media para subtitulado o traduccion de documentos.
- Verificacion de integridad en distribucion de modelos: los manifiestos SHA-256 permiten a pipelines de CI/CD validar que los pesos descargados no han sido alterados antes de desplegarlos.
- Procesamiento de audio con deteccion de voz: usar Silero VAD para segmentar grabaciones y traducir solo los tramos con habla, reduciendo coste computacional en dispositivos de borde.
- Traduccion por lotes en entornos aislados (air-gapped): instituciones con requisitos de privacidad pueden procesar documentos en servidores sin salida a internet usando los checkpoints CTranslate2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser CTranslate2 INT8, los checkpoints de 200M-320M ocupan aproximadamente 200-320 MB en memoria; pueden ejecutarse en CPU sin GPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte CUDA puede acelerar CTranslate2, aunque el diseno esta orientado a CPU y edge.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.), aunque el objetivo es CPU.
- Opciones de despliegue: CTranslate2 (runtime nativo), con posibilidad de integrarse en aplicaciones Python/C++ propias; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| VaaniSetu Edge Packs (IndicTrans2 destilado) | 200M-320M | no disponible | MIT | CTranslate2 INT8 | Traduccion indico-ingles offline en edge |
| IndicTrans2 original (AI4Bharat) | Varios tamanos (no disponible) | no disponible | MIT | PyTorch / safetensors | Traduccion indico-ingles en servidor |
| NLLB-200 (Meta) | 600M-54B | no disponible | CC-BY-NC (no comercial en algunas variantes) | PyTorch / safetensors | Traduccion multilingue de 200 lenguas |
| MarianMT (Helsinki-NLP) | ~75M-300M | no disponible | MIT / Apache-2.0 segun variante | PyTorch / safetensors | Traduccion por pares de lenguas |

## Limitaciones y advertencias

- No es un modelo entrenado desde cero: su rendimiento depende de los checkpoints IndicTrans2 subyacentes y de la calidad de la destilacion.
- No se documentan los idiomas exactos cubiertos ni la longitud de contexto soportada, lo que dificulta evaluar su idoneidad para pares de lenguas concretos.
- La cuantizacion INT8 puede introducir perdida de calidad respecto a los pesos originales en precision completa; no se han publicado metricas de degradacion.
- La model card no incluye resultados de benchmarks, por lo que no es posible comparar su calidad de traduccion con alternativas sin evaluacion propia.
- Los componentes de voz (Indic-Transcribe-core, Indic-Speak) estan bajo Indic Open Model License v1.0, distinta de la MIT del repositorio; es necesario revisar sus terminos para uso comercial.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; los modelos de traduccion pueden generar contenido incorrecto en dominios especializados o lenguas de bajos recursos.
- El repositorio tiene 0 descargas y 0 likes, y la fecha de creacion (2026-12-02) es futura respecto a la fecha actual, lo que sugiere que el paquete no ha sido validado por la comunidad.
- No se documenta soporte para tool calling, agentes ni razonamiento multi-paso; su uso esta acotado a traduccion y pipeline de voz.

## Enlaces

- Hugging Face: https://huggingface.co/ankitsrhbtu/vaanisetu-edge-packs
- Plataforma VaaniSetu: https://vaanisetu.pages.dev
- Organizacion Quantum Mind Network: https://www.quantummindnetwork.com
- AI4Bharat IndicTrans2: no disponible en la informacion proporcionada
- AI4Bharat IndicConformer: no disponible en la informacion proporcionada
- CTranslate2: no disponible en la informacion proporcionada
- Silero VAD: no disponible en la informacion proporcionada
