# Mahmoud5Mansour/xdailydialog-dialogue-en-it

## Resumen

El repositorio `Mahmoud5Mansour/xdailydialog-dialogue-en-it` agrupa seis modelos de generacion de dialogo entrenados para un proyecto de curso de procesamiento de lenguaje natural (opcion 2: generacion neural de dialogo). Cubre dos idiomas (ingles e italiano) y tres arquitecturas: un encoder-decoder GRU con atencion de Bahdanau implementado desde cero, un Transformer encoder-decoder tambien desde cero (sin usar `nn.Transformer*` ni `nn.MultiheadAttention`) y un ajuste fino de mT5-small con la libreria `transformers`.

El modelo se entrena sobre XDailyDialog (Li et al., 2019), con 10.548 dialogos de entrenamiento, 995 de validacion y 996 de test por idioma. El interes practico es limitado: se trata de un artefacto academico con metricas bajas (BLEU inferior a 1,5 en todos los casos) y pesos derivados de un corpus con licencia CC BY-NC-SA 4.0, por lo que no es apto para uso comercial. Su valor esta en servir como referencia reproducible de comparacion entre arquitecturas seq2seq clasicas y un modelo preentrenado ajustado, todo ejecutable en CPU.

El tamano del repositorio es de 3,0 GB, lo que incluye los seis conjuntos de pesos (tres arquitecturas por dos idiomas). La licencia declarada en Hugging Face es MIT, aunque la model card advierte explicitamente que los pesos derivan de un corpus CC BY-NC-SA 4.0 y estan destinados a investigacion y docencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres variantes: GRU encoder-decoder con atencion de Bahdanau; Transformer encoder-decoder desde cero; mT5-small ajustado |
| Parametros totales | No disponible (mT5-small: ~300M; las dos arquitecturas desde cero no reportan cifra) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card menciona "preprocessing caps" en `config.json`, sin cifra publicada) |
| Tipos de cuantizacion | No disponible (pesos en safetensors y PyTorch; no se documentan cuantizaciones) |
| Idiomas soportados | Ingles (en) e italiano (it) |
| Licencia | MIT declarada en Hugging Face; la model card advierte que los pesos derivan de XDailyDialog (CC BY-NC-SA 4.0) y son solo para docencia e investigacion |
| Formato de pesos | PyTorch / safetensors |
| Libreria | PyTorch (`torch`); mT5 requiere ademas `transformers` y `sentencepiece` |
| Tamano del repo | 3,0 GB |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

Se entrenan seis modelos en un mismo cuaderno: para cada idioma (en, it) hay un GRU encoder-decoder con atencion de Bahdanau, un Transformer encoder-decoder escrito desde cero sin usar los modulos `nn.Transformer*` ni `nn.MultiheadAttention` de PyTorch, y un mT5-small ajustado mediante `transformers`. Cada carpeta incluye un `config.json` con la arquitectura, hiperparametros, limites de preprocesado y estado de la ejecucion, de modo que `load_agent` no necesita informacion adicional.

Los datos provienen de XDailyDialog (Li et al., 2019), con 10.548 dialogos de entrenamiento, 995 de validacion y 996 de test por idioma. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO. La model card no reporta innovaciones tecnicas destacadas (decodificacion especulativa, atencion lineal, etc.); el enfasis esta en la implementacion didactica de las arquitecturas. Se ofrecen tres estrategias de decodificacion: greedy, beam y sampling. La model card advierte que mT5 en italiano colapsa hacia respuestas cortas y estereotipadas con decodificacion greedy, y recomienda beam o el Transformer desde cero para ese idioma.

## Capacidades

- Generacion de texto conversacional en ingles e italiano, en formato de respuesta a un turno dado con contexto opcional (`agent.reply(texto, context=[...])`).
- Generacion por lotes con seleccion de estrategia de decodificacion: greedy, beam o sampling.
- Modelo seq2seq puro de dialogo: no es un modelo de instrucciones general ni un asistente.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada a los dos idiomas entrenados (en, it).
- Ejecucion en CPU para los seis modelos.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Docencia y practicas de NLP: el repositorio sirve para comparar en un mismo cuaderno una arquitectura recurrente con atencion, un Transformer implementado desde cero y un modelo preentrenado ajustado, con metricas de BLEU, ROUGE-L y perplejidad sobre el mismo split de test.
- Reproduccion de experimentos academicos: los `config.json` incluidos en cada carpeta permiten recargar cada modelo sin reconstruir hiperparametros, lo que facilita replicar los resultados de la tabla de la model card.
- Linea base para investigacion en dialogo: los valores de BLEU (0,46-1,44) y ROUGE-L (0,055-0,136) sirven como referencia minima frente a la que medir modelos mas grandes o mejor entrenados en XDailyDialog.
- Demostracion interactiva en CPU: el Space `Mahmoud5Mansour/nlp-dialogue-demo` ejecuta los seis modelos en paralelo sobre CPU, util para ensenar diferencias cualitativas entre arquitecturas y estrategias de decodificacion.
- Estudio de degradacion multilingue: la advertencia sobre el colapso de mT5 en italiano con decodificacion greedy es un caso concreto para analizar el efecto de la decodificacion sobre modelos multilingues pequenos.
- Prototipado de generacion de respuestas en un dominio acotado (conversacion cotidiana en ingles o italiano): el Transformer desde cero ofrece ROUGE-L de 0,136 en ingles y 0,083 en italiano, suficiente para experimentos de investigacion pero no para produccion.

## Benchmarks y rendimiento

Resultados en el split de test, segun la model card (BLEU sobre texto detokenizado y sin distinguir mayusculas):

| Idioma | Modelo | BLEU | ROUGE-L | Perplejidad |
|---|---|---|---|---|
| Ingles | mT5-small | 1,44 | 0,111 | 15,48 |
| Ingles | Transformer | 1,12 | 0,136 | 23,40 |
| Ingles | Seq2Seq GRU | 0,81 | 0,135 | 25,59 |
| Italiano | mT5-small | 0,86 | 0,055 | 17,90 |
| Italiano | Transformer | 0,81 | 0,083 | 32,44 |
| Italiano | Seq2Seq GRU | 0,46 | 0,072 | 35,67 |

La perplejidad de mT5 se calcula por subpalabra, mientras que la de los modelos desde cero es por palabra, por lo que no son comparables en una misma escala. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la model card indica que los seis modelos se ejecutan en CPU. mT5-small tiene del orden de 300M de parametros, lo que en float32 supone aproximadamente 1,2 GB de memoria; las dos arquitecturas desde cero no publican su numero de parametros.
- GPU recomendadas: no se especifican. Dado el tamano, cualquier GPU consumer con 4-8 GB de VRAM deberia poder cargar mT5-small en float32; los modelos desde cero, al ser mas pequenos, caben con holgura.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.), aunque no hay cifras oficiales de consumo.
- Opciones de despliegue: carga directa con `torch` mediante `load_agent` (los modelos 1 y 2 solo requieren `torch`; mT5 requiere ademas `transformers` y `sentencepiece`). No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la informacion disponible. La unica comparacion interna es entre las tres arquitecturas del propio repositorio (GRU con atencion, Transformer desde cero y mT5-small ajustado), cuyos resultados aparecen en la seccion de benchmarks. Como referencia de categoria, los modelos de dialogo seq2seq ajustados sobre DailyDialog o XDailyDialog suelen emplear arquitecturas comparables (seq2seq con atencion o Transformers preentrenados), pero no hay datos en la informacion proporcionada para establecer una comparativa numerica con alternativas concretas.

## Limitaciones y advertencias

- Calidad baja: el BLEU maximo es 1,44 (mT5-small en ingles) y el minimo 0,46 (GRU en italiano); ROUGE-L no supera 0,136. Los modelos no son aptos para produccion.
- Restriccion de licencia: aunque Hugging Face declara MIT, la model card advierte que los pesos derivan de XDailyDialog (CC BY-NC-SA 4.0) y estan destinados a docencia e investigacion, no a uso comercial.
- Colapso de mT5 en italiano con decodificacion greedy: produce respuestas cortas y estereotipadas; se recomienda beam o el Transformer desde cero.
- Perplejidades no comparables entre mT5 (por subpalabra) y los modelos desde cero (por palabra).
- Cobertura linguistica limitada a ingles e italiano; no hay datos sobre otros idiomas.
- Longitud de contexto no publicada; los limites de preprocesado estan en `config.json` pero no se detallan en la model card.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos; al estar entrenados sobre un corpus de conversacion cotidiana, reflejaran los sesgos del dataset.
- Modelo de investigacion sin mantenimiento declarado: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 20 de diciembre de 2026.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Mahmoud5Mansour/xdailydialog-dialogue-en-it
- Demo en vivo (Space): https://huggingface.co/spaces/Mahmoud5Mansour/nlp-dialogue-demo
- Dataset XDailyDialog (Li et al., 2019): https://huggingface.co/datasets/li2019xdailydialog
- Referencia DailyDialog (Li et al., 2017): no se proporciona enlace en la informacion disponible.
