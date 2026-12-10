# AiRukua/150M-Kilat-SMALL-10B

## Resumen

Kilat SMALL 150M (publicado en Hugging Face como `AiRukua/150M-Kilat-SMALL-10B`, tambien referido en la model card como Kilat 2.0 150M MoE Base) es un modelo de lenguaje base preentrenado desde cero por el autor AiRukua. Se trata de un modelo compacto de aproximadamente 151,5 millones de parametros totales con unos 66,5 millones de parametros activos por token, construido sobre una arquitectura hibrida propietaria denominada Kilat v2.0 Macro-Synergy. El modelo combina tres ideas tecnicas: atencion lineal recurrente con decaimiento exponencial global, atencion latente multicabeza (MLA, inspirada en DeepSeek-V2) y mezcla de expertos fina (DeepSeekMoE) con ocho expertos enrutados y un experto compartido.

El modelo se entrena sobre texto educativo web de alta calidad del dataset FineWeb-Edu. La model card indica un preentrenamiento sobre 100 mil millones de tokens, con un checkpoint archivado de 10 mil millones de tokens bajo la etiqueta `10b`, que es el que corresponde a este repositorio. La ventana de contexto de preentrenamiento es de 2.048 tokens y el vocabulario es de 50.257 tokens con tokenizador BPE de nivel de byte (vocabulario GPT-2).

Su relevancia actual reside en que es un ejemplo de arquitectura sub-cuadratica hibrida a pequena escala, con un diseno que busca reducir el coste computacional y de memoria del estado KV sin renunciar a la calidad de un transformer denso de tamano comparable. Es un modelo base, no ajustado por instrucciones, orientado a investigacion de arquitecturas y a servir como punto de partida para fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kilat v2.0 Macro-Synergy: hibrida de atencion lineal recurrente con decaimiento exponencial global (capas pares) y atencion latente MLA (capas impares), con DeepSeekMoE |
| Parametros totales | 151.466.340 (~151,5 M) |
| Parametros activos | 66.531.684 (~66,5 M) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (la model card no documenta cuantizaciones oficiales; el repositorio solo contiene safetensors en precision completa) |
| Idiomas soportados | Ingles (etiqueta `en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, con `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo tiene 12 capas organizadas en dos tipos alternos. Las capas pares usan una ruta de decaimiento exponencial global (atencion lineal recurrente) que evoluciona un estado recurrente \(S_t\) con un factor de decaimiento \(\lambda = \sigma(\text{log\_lambda}) \in (0,1)\), operando en tiempo lineal \(\mathcal{O}(S)\) y con memoria constante \(\mathcal{O}(1)\) por paso durante la decodificacion autorregresiva. Las capas impares usan atencion latente multicabeza (MLA) con compresion de baja dimension: las claves y valores se proyectan a un espacio latente de 96 dimensiones (ratio de compresion 4x respecto al estado KV completo), y las consultas y claves reciben embeddings rotatorios desacoplados (RoPE) de 32 dimensiones para preservar la conciencia posicional de largo alcance sin almacenar estados KV de rango completo.

La dimension oculta es 384, con 6 cabezas de atencion de dimension 64. La capa de mezcla de expertos sigue el esquema DeepSeekMoE: 8 expertos enrutados de tipo SwiGLU con seleccion Top-2 mediante softmax con puerta, mas 1 experto compartido siempre activo. El tamano intermedio de cada experto es 1.024 (expansion SwiGLU de 8/3 × d_model). Los pesos del `lm_head` estan atados a los del embedding de entrada (`wte`). El entrenamiento se realiza desde cero sobre FineWeb-Edu; la model card no detalla la composicion exacta del dataset, el numero de pasos ni si hubo fases de RLHF o DPO (al ser un modelo base, no se espera alineacion por preferencias).

## Capacidades

- Generacion de texto autoregresiva en ingles: continuacion de prompts, completado de frases y generacion libre.
- Razonamiento basico y conocimiento enciclopedico de dominio educativo, derivado del corpus FineWeb-Edu.
- Generacion de codigo y explicaciones tecnicas de nivel introductorio, limitada por el tamano del modelo.
- Capacidades matematicas elementales, sin garantias de precision en razonamiento multi-paso.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso orquestado.
- Capacidades multilingues limitadas al ingles; la model card solo declara `en`.
- No es un modelo de instrucciones: no hay modo thinking, vision ni audio documentados.
- Arquitectura optimizada para inferencia con memoria de estado constante en decodificacion, gracias a las capas de atencion lineal recurrente.

## Casos de uso

- Investigacion de arquitecturas sub-cuadraticas: sirve como banco de pruebas reproducible para comparar atencion lineal recurrente con MLA frente a transformers densos de tamano similar en tareas de modelado de lenguaje.
- Fine-tuning para clasificacion de texto educativo: al ser un modelo base pequeno y con licencia Apache 2.0, se puede ajustar para tareas de etiquetado o filtrado de contenido en ingles con requisitos de hardware modestos.
- Generacion de texto de bajo coste en entornos con recursos limitados: sus 66,5 M de parametros activos y su estado recurrente de memoria constante permiten desplegarlo en CPU o GPU de gama baja para completado de texto.
- Prototipado de pipelines de generacion: util para validar integraciones con `transformers` y `trust_remote_code` antes de escalar a modelos mayores de la misma familia.
- Educacion e investigacion docente: ejemplo didactico de implementacion de MoE con experto compartido y de atencion latente comprimida, con formulas explicitas en la model card.
- Experimentos de destilacion o inicializacion: puede servir como modelo inicial para destilar conocimiento desde modelos mayores en ingles, dado su bajo coste de entrenamiento.
- Evaluacion de tecnicas de cuantizacion: aunque no hay cuantizaciones oficiales, su tamano permite probar esquemas de cuantizacion en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de perplejidad comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 0,3 GB para los pesos (151,5 M de parametros), mas overhead de activaciones y cache; en la practica, menos de 2 GB en total.
- VRAM estimada en fp32: aproximadamente 0,6 GB para los pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior permite ejecutar el modelo con holgura. Tambien es viable en GPU de portatil y en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM; tambien en CPU con `device_map="cpu"`.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por el codigo personalizado); no hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI en la informacion disponible, y la naturaleza de codigo personalizado de la arquitectura hace probable que requiera adaptaciones.
- Latencia y throughput estimados: no disponibles. La arquitectura de atencion lineal recurrente reduce el coste de decodificacion a memoria constante, lo que en teoria favorece el throughput en secuencias largas, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kilat SMALL 150M (este modelo) | 151,5 M | 66,5 M | 2.048 | Apache 2.0 | Hugging Face, requiere `trust_remote_code` |
| GPT-2 small | 124 M | 124 M (denso) | 1.024 | MIT | Amplia, soporte nativo en transformers |
| SmolLM-135M | 135 M | 135 M (denso) | 2.048 | Apache 2.0 | Hugging Face, transformers nativo |
| Qwen2.5-0.5B | 494 M | 494 M (denso) | 32.768 | Apache 2.0 | Hugging Face, transformers nativo |

La comparativa es orientativa: no hay datos de rendimiento publicados para Kilat SMALL 150M que permitan una comparacion cuantitativa con estos modelos. Kilat destaca por su arquitectura hibrida y su naturaleza MoE, mientras que los alternativos ofrecen contextos mayores y soporte nativo sin codigo personalizado.

## Limitaciones y advertencias

- Modelo base sin alineacion: no esta ajustado por instrucciones ni por preferencias humanas, por lo que no debe usarse directamente como asistente conversacional sin fine-tuning.
- Riesgo de alucinacion: como todo modelo de lenguaje pequeno, puede generar afirmaciones factualmente incorrectas con alta confianza, especialmente en dominios especializados.
- Sesgos conocidos: entrenado sobre FineWeb-Edu, hereda los sesgos del corpus web educativo en ingles; no se documentan evaluaciones de sesgo.
- Limitacion idiomatica: solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Ventana de contexto corta: 2.048 tokens, insuficiente para tareas de contexto largo o documentos extensos.
- Requiere `trust_remote_code=True`: la arquitectura personalizada implica ejecutar codigo del autor, lo que supone un riesgo de seguridad en entornos de produccion y complica el despliegue en servidores de inferencia estandar.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo base sin garantias de calidad, su uso en produccion requiere validacion previa.
- No hay cuantizaciones oficiales ni soporte confirmado en frameworks de inferencia optimizados, lo que limita el despliegue a `transformers`.
- La discrepancia entre el nombre del repositorio (`150M-Kilat-SMALL-10B`) y el identificador usado en el codigo de ejemplo (`AiRukua/Kilat2.0-150M-MoE-Base`) puede causar confusion al cargar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AiRukua/150M-Kilat-SMALL-10B
- Dataset de entrenamiento FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
- Referencia arquitectonica DeepSeek-V2 (MLA): no disponible en la informacion proporcionada
- Paper o blog del autor sobre Kilat v2.0: no disponible en la informacion proporcionada
