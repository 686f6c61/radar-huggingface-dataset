# AiRukua/Kilat2.0-150M-MoE-Base

## Resumen

Kilat 2.0 150M MoE Base es un modelo de lenguaje de tipo base (preentrenado, sin ajuste fino) desarrollado por AiRukua. Se trata de un modelo compacto de aproximadamente 151,5 millones de parametros totales con 66,5 millones activos por token, construido sobre una arquitectura hibrida propietaria denominada Kilat v2.0 Macro-Synergy. Combina tres mecanismos: atencion lineal recurrente con decaimiento exponencial global (sub-cuadratica), atencion latente multi-cabeza (MLA, inspirada en DeepSeek-V2) y mezcla de expertos fina (DeepSeekMoE) con 8 expertos enrutados y 1 experto compartido.

El modelo se entrena desde cero sobre 10.000 millones de tokens del corpus educativo FineWeb-Edu, con una ventana de contexto de 2.048 tokens y un vocabulario de 50.257 tokens (tokenizador BPE a nivel de byte, vocabulario GPT-2). Su proposito es ofrecer capacidad de un modelo denso de ~151M con el coste computacional de uno de ~66M por token, lo que lo hace atractivo para entornos con recursos limitados.

Es relevante en el ecosistema open source por su combinacion poco habitual de atencion lineal y MLA en un modelo de este tamano, y por publicarse bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. No obstante, al ser un modelo base sin instrucciones ni alineacion, su utilidad practica requiere ajuste posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 6 capas de atencion lineal recurrente con decaimiento exponencial global + 6 capas de MLA latente, con DeepSeekMoE (8 expertos enrutados Top-2 + 1 experto compartido) |
| Parametros totales | 170.765.124 (segun safetensors); la model card declara 151.466.340 (~151,5M) |
| Parametros activos | 66.531.684 (~66,5M) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (solo se mencionan pesos en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura Kilat v2.0 Macro-Synergy alterna dos tipos de capas. Las capas pares implementan un estado recurrente con decaimiento exponencial global: el estado S_t evoluciona como S_t = lambda * S_{t-1} + K_t^T V_t, con lambda = sigmoide(log_lambda) en (0,1), y la salida se normaliza por la suma de decaimientos. Esto proporciona tiempo lineal O(S) y memoria constante O(1) por paso durante la decodificacion autoregresiva. Las capas impares usan MLA latente: las claves y valores se comprimen en un espacio latente de dimension 96 (ratio de compresion 4x respecto a la dimension del modelo), y las consultas y claves reciben RoPE desacoplado con dimension 32.

La componente MoE sigue el esquema DeepSeekMoE: 8 expertos enrutados tipo SwiGLU con seleccion Top-2 mediante softmax con puerta, mas 1 experto compartido siempre activo. El tamano intermedio de cada experto es 1.024 (expansion 8/3 x d_model). El modelo tiene 12 capas, dimension oculta 384, 6 cabezas de atencion con dimension de cabeza 64, weight tying entre lm_head y wte, y un tokenizador BPE a nivel de byte con vocabulario GPT-2 de 50.257 tokens.

El entrenamiento se realizo desde cero sobre 10.000 millones de tokens de FineWeb-Edu (texto web educativo de alta calidad). No se documenta en la informacion disponible si hubo RLHF, DPO u otras fases de alineacion; al tratarse de un modelo base, no se espera que las haya.

## Capacidades

- Generacion de texto autoregresiva en ingles, con capacidad de continuacion de texto educativo y tecnico.
- Razonamiento basico derivado del preentrenamiento en FineWeb-Edu (contenido educativo y cientifico).
- Procesamiento de secuencias con coste lineal y memoria constante gracias a las capas de atencion lineal recurrente.
- Compresion eficiente del estado KV mediante MLA, lo que reduce el coste de memoria en contexto largo dentro de su ventana de 2.048 tokens.
- Capacidad multilingue limitada al ingles; no se documenta soporte de otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (thinking mode).
- Al ser un modelo base, no esta ajustado para seguir instrucciones ni para conversacion.

## Casos de uso

- Punto de partida para ajuste fino supervisado (SFT): al ser un modelo base Apache 2.0 de ~151M parametros, es adecuado para experimentar con ajuste fino en una unica GPU consumer y evaluar la arquitectura Kilat v2.0 en tareas concretas.
- Generacion de texto educativo y divulgativo: el preentrenamiento en FineWeb-Edu lo hace util para continuar textos de biologia, fisica, genetica o informatica, como muestran los ejemplos de la model card.
- Investigacion en arquitecturas hibridas: sirve como banco de pruebas reproducible para comparar atencion lineal con decaimiento global frente a atencion cuadratica clasica en modelos pequenos.
- Estudio de eficiencia de MoE en modelos pequenos: permite medir el equilibrio entre parametros totales y activos (151,5M vs 66,5M) en tareas de generacion, util para investigacion sobre enrutamiento de expertos.
- Prototipado de pipelines de generacion con `transformers`: su integracion con AutoModelForCausalLM y TextStreamer permite validar rapidamente flujos de inferencia en local.
- Educacion y docencia: adecuado para demostrar conceptos de atencion lineal, MLA y MoE en cursos o talleres, dado su tamano manejable y su licencia permisiva.
- Generacion de datos sinteticos a pequena escala: puede usarse para producir texto de dominio educativo que luego se filtre y se use en experimentos de destilacion o aumento de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,35 GB para los pesos (170,8M parametros x 2 bytes), mas overhead de activaciones y cache; en la practica cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- En float32: aproximadamente 0,7 GB para los pesos, tambien holgado en GPUs consumer.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU para pruebas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 4 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por el codigo personalizado); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF limita el despliegue en llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kilat 2.0 150M MoE Base | 170,8M (declarado 151,5M) | 66,5M | 2.048 | Apache 2.0 | Hugging Face |
| SmolLM2-135M | 135M | 135M (denso) | 8.192 | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 494M | 494M (denso) | 32.768 | Apache 2.0 | Hugging Face |
| DeepSeek-V2 (referencia arquitectonica) | 236B | 21B | 128K | DeepSeek License | Hugging Face |

La comparativa con SmolLM2-135M y Qwen2.5-0.5B es orientativa por tamano y categoria (modelos pequenos open source); no se dispone de datos de rendimiento comparativo para Kilat 2.0 en la informacion proporcionada. DeepSeek-V2 se incluye como referencia de la que se inspiran MLA y DeepSeekMoE, no como competidor directo.

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones: no sigue ordenes, no mantiene conversaciones y no esta alineado; requiere SFT o ajuste posterior para uso practico.
- Entrenado unicamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Ventana de contexto limitada a 2.048 tokens, muy inferior a la de modelos contemporaneos de tamano similar.
- Riesgo de alucinacion inherente a un modelo base pequeno entrenado con 10.000 millones de tokens; la cobertura factual es limitada.
- Posibles sesgos heredados de FineWeb-Edu (texto web filtrado por criterios educativos), no documentados ni mitigados.
- Requiere `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar codigo personalizado del autor; conviene revisar dicho codigo antes de usarlo en produccion.
- No se documentan pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en herramientas como llama.cpp u Ollama.
- Discrepancia entre el recuento de parametros de safetensors (170,8M) y el declarado en la model card (151,5M); conviene verificarlo antes de planificar recursos.
- Aunque la licencia Apache 2.0 permite uso comercial, la falta de benchmarks y de alineacion hace recomendable una evaluacion exhaustiva antes de cualquier despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AiRukua/Kilat2.0-150M-MoE-Base
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
