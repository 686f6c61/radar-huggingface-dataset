# Axyndra-Research/gemma-4-E2B-skyfall-v1.5-coreai

## Resumen

Axyndra Skyfall v1.5 Core AI es un bundle LiteRT-LM para el Apple Neural Engine (Core AI) derivado por ajuste fino de `google/gemma-4-E2B-it-qat-mobile-transformers`, la variante móvil cuantizada de Gemma 4 con 2 mil millones de parámetros efectivos. Lo publica Axyndra-Research y está orientado a un caso de uso muy concreto: el grounding de interfaz gráfica (GUI grounding) y el control de escritorio por comandos en lenguaje natural dentro de la aplicación Skyfall en macOS.

El modelo parte de la arquitectura Gemma 4 multimodal (entrada de imagen y texto, salida de texto) y se distribuye como archivo `.litertlm` de 3,19 GB con cuantización mixta 4-bit/2-bit (`wNa8o8`) preparada para ejecutarse en la NPU de Apple Silicon. El ajuste es quirúrgico: según el autor, solo se modifican el 0,60 % de los pesos de 4 bits y el 0,04 % de los de 2 bits respecto al modelo base de Google.

Su relevancia está en que demuestra que un ajuste de bajo coste sobre un modelo móvil de 2B puede mejorar de forma sustancial tareas de localización de elementos en pantalla (44,0 % en `ground_200` frente al 6,0 % del base) manteniendo la perplejidad de lenguaje general en 28,136 (frente a 77,063 del base). La licencia es la Gemma de Google y el único idioma declarado es el inglés.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4, entrada imagen-texto, salida texto), contenedor LiteRT-LM Core AI para Apple Neural Engine |
| Parametros totales | No disponible de forma explícita; el modelo base es Gemma 4 E2B (2B efectivos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible; el nombre del archivo indica `4k` |
| Tipos de cuantizacion | Mixta 4-bit y 2-bit (`wNa8o8`), QAT en el modelo base; escalas fp16 en evaluación |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Gemma (licencia de Google) |
| Formato de pesos | LiteRT-LM (`.litertlm`), 3.193.123.456 bytes |

## Arquitectura y entrenamiento

El modelo se construye sobre `google/gemma-4-E2B-it-qat-mobile-transformers`, un Gemma 4 multimodal de la familia E2B (2B parámetros efectivos) con cuantización consciente del entrenamiento (QAT) para despliegue móvil. El bundle Core AI empaqueta los tensores en un formato mixto `wNa8o8` en el que las capas MLP superiores se cuantizan a 2 bits y el resto a 4 bits, con el objetivo de encajar en el Apple Neural Engine.

El ajuste fino es extremadamente selectivo: el autor reporta cambios en 4.221.874 de 703.070.208 pesos de 4 bits (0,60 %) y en 485.999 de 1.132.462.080 pesos de 2 bits (0,04 %) respecto al base de Google. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. La evaluación se realizó con `QuantizedLinear` nativo, escalas fp16 y decodificación greedy (`top_k=1`, `temperature=0.0`) sobre `data_v13`, con 75 capturas de ventana única y 125 de escritorio completo sin solapamiento SHA-256 con el conjunto de entrenamiento.

## Capacidades

- Generación de texto e imágenes a texto (pipeline `image-text-to-text`).
- Grounding de GUI: localización de elementos en capturas de pantalla, con salida parseable en 200/200 casos en `ground_200`.
- Comprensión de comandos hablados en lenguaje natural (`natural_test`: 29/30, 96,7 %).
- Juicio de segunda opinión con umbral de logits (`SO_40 @ -9.0`: 20/1/19/0, 100 % de recall y 5 % de FPR).
- Control de escritorio y flujos de computer use dentro de Skyfall.
- Capacidades de accesibilidad derivadas del grounding de interfaz.
- Ejecución en dispositivo (on-device) sobre Apple Neural Engine en macOS.
- No se documentan en la información disponible soporte de tool calling, modo de razonamiento extendido ni capacidades de audio.

## Casos de uso

- Automatización de escritorio en macOS: el modelo localiza botones, campos y controles sobre capturas de pantalla y devuelve coordenadas utilizables por Skyfall para ejecutar clics y entradas de texto, con 44,0 % de acierto en `ground_200` y 200/200 salidas parseables.
- Asistentes de accesibilidad: usuarios con dificultades motoras pueden dictar comandos en lenguaje natural ("abre el panel de ajustes") y el modelo traduce la intención en una acción sobre la GUI, con 96,7 % de acierto en comandos hablados.
- Agentes de computer use en local: al ejecutarse en la NPU sin enviar capturas a la nube, es adecuado para flujos que manejan información sensible en pantalla.
- Filtro de segunda opinión en pipelines de agentes: el umbral `secondOpinionThreshold: -9` permite usar el modelo como juez que valida o descarta acciones propuestas por otro agente, con 100 % de recall y 5 % de falsos positivos en `SO_40`.
- Automatización de pruebas de interfaz: generación de localizadores visuales sobre capturas de aplicaciones para suites de QA que no tienen selectores estables.
- Integración OTA en aplicaciones macOS: el repositorio incluye un `models.json` listo para el mecanismo de actualización de Skyfall, lo que permite distribuir el bundle sin intervención manual del usuario.

## Benchmarks y rendimiento

Evaluación con `QuantizedLinear` nativo, `--fp16-scales` y decodificación greedy sobre `data_v13`:

| Modelo | `ground_200` ↑ | win / 75 | desk / 125 | `mean_l2` ↓ | parsed | `SO_40 @ -9.0` (TP/FP/TN/FN) | `natural_test` ↑ | `everyday` ↑ | `WT2 PPL` ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `qat-mobile-base` (base de Google) | 12/200 (6,0 %) | 6/75 | 6/125 | 0,1922 | 67/200 | 20/20/0/0 (100 % FPR) | 15/30 (50,0 %) | 7/11 (63,6 %) | 77,063 |
| `Kamil v1.1` (Core AI) | 87/200 (43,5 %) | 41/75 | 46/125 | 0,1748 | 197/200 | 17/2/18/3 (85 % rec, 10 % FPR) | 27/30 (90,0 %) | 10/11 (90,9 %) | 317,177 |
| **Axyndra v1.5 Core AI** | **88/200 (44,0 %)** | 40/75 | **48/125** | **0,1673** | **200/200** | **20/1/19/0 (100 % rec, 5 % FPR)** | **29/30 (96,7 %)** | 9/11 (81,8 %) | **28,136** |
| Desktop v1.5 INT4 (referencia, 4-bit) | 107/200 (53,5 %) | 47/75 | 60/125 | 0,1432 | 200/200 | 20/0/20/0 (0 % FPR) | 29/30 (96,7 %) | 9/11 | 19,167 |

Frente a `Kamil v1.1`, en el mismo contenedor Core AI 4-bit/2-bit, la perplejidad `WT2` mejora 11,27 veces (28,136 frente a 317,177), el gap de separación de logits en `SO_40` pasa de −2,81 a +3,81 y el `mean_l2` baja de 0,1748 a 0,1673.

## Requisitos de hardware

- Tamaño del bundle: 3.193.123.456 bytes (aproximadamente 3,2 GB), con cuantización mixta 4-bit/2-bit.
- Destino principal: Apple Neural Engine (NPU) en Apple Silicon, mediante el backend Core AI de LiteRT-LM.
- La ejecución real en dispositivo con `--backend=npu` requiere verificación en hardware Apple Silicon con macOS 27 o superior, según el autor.
- No se han publicado cifras de latencia ni de throughput en la información disponible.
- No se indican requisitos de VRAM para GPU NVIDIA ni compatibilidad con vLLM, llama.cpp, Ollama o TGI; el formato `.litertlm` es específico de LiteRT-LM.
- Existen variantes alternativas del mismo ajuste para otros entornos: Desktop 4-bit INT4 (Windows DX12 / CPU) y BF16 completo, publicadas en repositorios separados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | `ground_200` | `WT2 PPL` | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Axyndra v1.5 Core AI | 2B efectivos (base E2B) | no disponible (`4k` en el nombre) | 44,0 % | 28,136 | Gemma | LiteRT-LM, macOS ANE |
| Gemma 4 E2B QAT mobile (base) | 2B efectivos | no disponible | 6,0 % | 77,063 | Gemma | LiteRT-LM |
| Kamil v1.1 (Core AI) | 2B efectivos | no disponible | 43,5 % | 317,177 | no disponible | LiteRT-LM, macOS ANE |
| Axyndra v1.5 Desktop INT4 | 2B efectivos | no disponible | 53,5 % | 19,167 | Gemma | INT4, Windows DX12 / CPU |
| Axyndra v1.5 BF16 | 2B efectivos | no disponible | no disponible | no disponible | Gemma | BF16 completo |

## Limitaciones y advertencias

- El techo de rendimiento en Core AI está limitado por la cuantización a 2 bits de las MLP superiores: el grounding cae al 44,0 % frente al 53,5 % de la variante Desktop todo en 4 bits.
- La suite `everyday` empeora respecto a `Kamil v1.1`: 9/11 (81,8 %) frente a 10/11 (90,9 %).
- La verificación en hardware real con `--backend=npu` en Apple Silicon con macOS 27 o superior está pendiente; las cinco comprobaciones de integridad del bundle pasaron, pero no sustituyen a una prueba en dispositivo.
- El modelo solo declara inglés, por lo que los comandos en castellano no están cubiertos.
- Riesgo de alucinación en coordenadas y elementos inexistentes: aunque `parsed` es 200/200, el acierto de grounding es del 44,0 %, de modo que más de la mitad de las localizaciones no son correctas.
- El umbral `secondOpinionThreshold: -9` está calibrado para este bundle concreto; cambiarlo altera el equilibrio entre recall y falsos positivos.
- La licencia Gemma impone sus propios términos de uso, con obligaciones de atribución y restricciones de uso comercial que deben revisarse antes de desplegar.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Axyndra-Research/gemma-4-E2B-skyfall-v1.5-coreai
- Variante Desktop 4-bit INT4: https://huggingface.co/Axyndra-Research/gemma-4-E2B-skyfall-v1.5
- Variante BF16: https://huggingface.co/Axyndra-Research/gemma-4-E2B-skyfall-v1.5-BF16
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-mobile-transformers
- Repositorio Skyfall: https://github.com/PycKamil/skyfall
