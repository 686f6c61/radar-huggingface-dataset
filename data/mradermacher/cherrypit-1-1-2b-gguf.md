# mradermacher/CherryPit-1.1-2B-GGUF

## Resumen

CherryPit-1.1-2B es un modelo de lenguaje pequeno (SLM) de 2.516.756.480 parametros, desarrollado por DRUPEs y distribuido en formato GGUF por mradermacher. Esta orientado a tareas de generacion de codigo, desarrollo web, matematicas, razonamiento y tool calling, con un enfoque explicito en despliegue on-device. Su tamano compacto lo situa en la franja de los modelos que pueden ejecutarse en hardware de consumo, lo que resulta relevante para aplicaciones de inferencia local con requisitos de privacidad o latencia baja.

El modelo base es DRUPEs/CherryPit-1.1-2B y la familia esta etiquetada como minicpm, lo que sugiere que su arquitectura deriva de la familia MiniCPM. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, un punto diferencial frente a otros SLM con licencias mas restrictivas. La model card no detalla la longitud de contexto ni la composicion del dataset de entrenamiento.

Esta ficha documenta la version cuantizada publicada por mradermacher, que incluye 11 variantes GGUF desde Q2_K (1,1 GB) hasta f16 (5,1 GB). Es la opcion practica para desplegar el modelo con llama.cpp u Ollama, dado que el repositorio original en safetensors no se distribuye en este espacio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia etiquetada como minicpm) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (el modelo base en safetensors) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la model card proporcionada. La etiqueta minicpm y la naturaleza del modelo base (DRUPEs/CherryPit-1.1-2B) apuntan a un transformer decoder-only de la familia MiniCPM, pero no se confirma el tipo exacto de atencion, el esquema de normalizacion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa. Tampoco se documenta el numero de tokens de entrenamiento, la composicion del corpus ni si se aplicaron fases de RLHF o DPO.

La informacion disponible solo cubre el proceso de cuantizacion estatica realizado por mradermacher sobre los pesos en formato Hugging Face. La model card indica que se usaron cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1, convert_type hf) y que no se han publicado cuantizaciones ponderadas o con imatrix en el momento de la publicacion. No hay datos sobre el dataset, el proceso de alineamiento ni innovaciones tecnicas de entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte multi-turno segun la etiqueta conversational.
- Generacion de codigo y asistencia en desarrollo web, segun las etiquetas code, coding y web-development.
- Razonamiento matematico basico, segun la etiqueta math.
- Tool calling y function calling, segun la etiqueta tool-calling.
- Razonamiento multi-paso orientado a agentes, segun la etiqueta reasoning.
- Disenado para inferencia on-device, segun la etiqueta on-device.
- Soporte unicamente de ingles; no se declaran capacidades multilingues.
- No se declaran capacidades de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Asistente de codigo en el editor: el modelo puede autocompletar y generar fragmentos de codigo en ingles dentro de extensiones tipo Continue o similares, ejecutandose en local con la cuantizacion Q4_K_M (1,7 GB) para mantener latencia baja en un portatil.
- Generacion de codigo para desarrollo web: con las etiquetas web-development y coding, encaja en tareas de scaffolding de HTML, CSS y JavaScript en entornos con requisitos de privacidad, sin enviar codigo a la nube.
- Automatizacion de tool calling en agentes ligeros: el modelo puede emitir llamadas a funciones en pipelines de automatizacion domestica o scripts internos, donde un SLM de 2B reduce coste y latencia frente a modelos de mayor tamano.
- Resolucion de problemas matematicos y razonamiento basico: util para tutoria automatizada o validacion de calculos en aplicaciones educativas que se ejecutan en dispositivos sin GPU dedicada.
- Prototipado rapido en entornos con recursos limitados: al caber en 1,1-2,8 GB de RAM/VRAM segun cuantizacion, permite iterar sobre prompts y flujos agenticos en portatiles o mini-PC antes de escalar a modelos mayores.
- Chatbot local de atencion al cliente en ingles: para escenarios con conversaciones multi-turno y datos sensibles, el despliegue on-device con Ollama o llama.cpp evita la exposicion de datos a terceros.
- Filtrado y clasificacion de codigo en CI/CD: integrado como paso de validacion, puede generar o revisar parches pequenos en ingles dentro de pipelines automatizados, con la cuantizacion Q8_0 (2,8 GB) para maximizar calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 1,1 GB (Q2_K) y 5,1 GB (f16); la opcion recomendada Q4_K_M ocupa 1,7 GB y Q8_0 ocupa 2,8 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) es suficiente para las cuantizaciones Q4 y Q5; para f16 se recomienda 8 GB o mas (RTX 3060 Ti, RTX 4070). En entornos de servidor, A100 o H100 no aportan ventaja significativa por el tamano del modelo, salvo por concurrencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada moderna e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI, aunque no se documenta en esta ficha.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CherryPit-1.1-2B (este) | 2,52 B | no disponible | Apache 2.0 | GGUF, safetensors | Enfoque en codigo, web, math y tool calling; solo ingles |
| Qwen2.5-Coder-1.5B | 1,54 B | 32 K (segun model card publica) | Apache 2.0 | safetensors, GGUF | Referencia en codigo para tamano similar; multilingue |
| SmolLM2-1.7B | 1,71 B | 8 K (segun model card publica) | Apache 2.0 | safetensors, GGUF | SLM generalista de Hugging Face; multilingue |
| Gemma-2-2B | 2,61 B | 8 K (segun model card publica) | Gemma Terms | safetensors, GGUF | Mayor tamano y contexto; licencia no Apache |

La comparativa se basa en datos publicos de las model cards de los modelos alternativos; no se dispone de resultados de benchmarks de CherryPit-1.1-2B para comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues, por lo que su uso en castellano no esta respaldado por la model card.
- No se documenta la longitud de contexto, lo que impide planificar aplicaciones con ventanas largas sin validacion empirica.
- Riesgo de alucinacion inherente a un modelo de 2B parametros; no se han publicado evaluaciones de fidelidad.
- No hay informacion sobre sesgos, datos de entrenamiento ni procesos de alineamiento, lo que dificulta evaluar riesgos eticos.
- Las cuantizaciones Q2_K y Q3_K_M degradan la calidad de forma notable segun la propia model card (Q3_K_M marcada como lower quality); para produccion se recomienda Q4_K_M o superior.
- No se han publicado cuantizaciones ponderadas o con imatrix, lo que limita la calidad maxima alcanzable en tamanos bajos.
- La licencia Apache 2.0 permite uso comercial, pero al no conocerse la procedencia de los datos de entrenamiento del modelo base, conviene revisar la model card original de DRUPEs/CherryPit-1.1-2B antes de desplegar en produccion.
- El repositorio tiene solo 122 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy baja y ausencia de validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/CherryPit-1.1-2B-GGUF
- Modelo base: https://huggingface.co/DRUPEs/CherryPit-1.1-2B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#CherryPit-1.1-2B-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guia sobre tipos de cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
