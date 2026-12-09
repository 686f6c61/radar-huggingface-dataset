# illitan/Hy-MT3-1.8B-4bit

## Resumen

Hy-MT3-1.8B-4bit es una versión cuantizada a 4 bits del modelo de traducción tencent/Hy-MT3-1.8B, publicada por el usuario illitan y optimizada para ejecutarse en Apple Silicon mediante el framework MLX. El modelo base lo desarrolla Tencent y emplea la arquitectura HunYuanDenseV1ForCausalLM con 1.791.080.448 parámetros (aproximadamente 1,8 mil millones), orientada específicamente a la traducción automática entre 102 idiomas.

La relevancia de esta variante radica en su empaquetado: la cuantización a 4 bits con grupo de 64 y modo afín (unos 4,5 bits por peso) reduce el repositorio a aproximadamente 1,0 GB en un único archivo safetensors, lo que permite ejecutar un modelo multilingüe de traducción en portátiles y equipos de sobremesa con chip de Apple sin necesidad de GPU dedicada. La conversión se realizó con mlx-lm 0.32.2 sobre MLX 0.32.5.

El modelo conserva la licencia Apache 2.0 del modelo base y la tarea declarada de traducción multilingüe, aunque el pipeline registrado en Hugging Face es text-generation. Es una opción práctica para quienes necesitan traducción local, privada y de baja latencia en hardware de consumo de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HunYuanDenseV1ForCausalLM (Hunyuan Dense V1) |
| Parametros totales | 1.791.080.448 (aproximadamente 1,8 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, group size 64, modo afín (aproximadamente 4,5 bits por peso) |
| Idiomas soportados | 102 idiomas, entre ellos zh, en, es, de, fr, it, pt, ru, ja, ko, ar, hi, yue y muchos otros de bajos recursos |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (model.safetensors, aproximadamente 1,0 GB) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura HunYuanDenseV1ForCausalLM, un transformer denso de tipo causal con aproximadamente 1,8 mil millones de parámetros. Esta variante no modifica la arquitectura: solo aplica cuantización de pesos a 4 bits con tamaño de grupo 64 y modo afín mediante mlx-lm, lo que produce pesos de aproximadamente 4,5 bits efectivos por parámetro.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas del modelo base más allá de su orientación a traducción multilingüe. La model card remite a la del modelo base (tencent/Hy-MT3-1.8B) para plantillas de prompt y resultados de evaluación.

## Capacidades

- Traducción automática entre 102 idiomas, incluyendo pares de lenguas de bajos recursos como km, my, bo, ug, ceb, war o yue.
- Generación de texto conversacional mediante plantilla de chat (apply_chat_template).
- Traducción con instrucciones de estilo y terminología: la model card base documenta plantillas para terminología, estilo, delimitadores y datos estructurados.
- Salida controlada: admite prompts que restringen la respuesta únicamente al texto traducido, sin explicaciones adicionales.
- Soporte de decodificación con parámetros recomendados: temperatura 0,7, top_p 0,6, top_k 20 y penalización por repetición de 1,05.
- Ejecución local en Apple Silicon mediante MLX, sin dependencia de servicios en la nube.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Traducción local en portátiles Mac: el modelo cabe en aproximadamente 1 GB de pesos y se ejecuta con mlx-lm en chips Apple Silicon, lo que permite traducir documentos sin enviar datos a terceros.
- Traducción de documentación técnica y manuales: con 102 idiomas cubiertos y plantillas de terminología del modelo base, se puede fijar glosario y estilo para mantener coherencia en textos largos por fragmentos.
- Atención al cliente multilingüe: integrado en un backend de MLX, traduce mensajes entrantes y salientes en tiempo real para soporte en decenas de idiomas con latencia baja en hardware de consumo.
- Localización de aplicaciones y sitios web: traducción por lotes de cadenas de interfaz y textos de marketing, con salida restringida al texto traducido para facilitar el parseo automático.
- Traducción de contenido para comunidades de lenguas minoritarias: cobertura de idiomas como ceb, war, yue, bo o ug que rara vez aparecen en modelos de traducción de tamaño pequeño.
- Prototipado e investigación en traducción automática: al ser un modelo denso de 1,8 B con licencia Apache 2.0, sirve como base para fine-tuning o para experimentos de evaluación multilingüe en entornos con recursos limitados.
- Procesamiento de correspondencia y documentos personales: flujo completamente offline en el dispositivo, adecuado para material sensible que no debe salir del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta variante remite a la del modelo base tencent/Hy-MT3-1.8B para los resultados de evaluación, que no se incluyen en los datos proporcionados.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 1,0 GB para los pesos en 4 bits, más overhead de activaciones y KV cache; en la práctica, unos 2-3 GB de memoria unificada para inferencia con contexto moderado.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4 y superiores) mediante el framework MLX; no está pensado para GPU NVIDIA ni AMD.
- Cabe en equipos de consumo con chip Apple: cualquier Mac con 8 GB o más de memoria unificada debería poder ejecutarlo.
- Opciones de despliegue: mlx-lm (librería de referencia para esta variante). No se proporcionan pesos GGUF ni instrucciones para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponible; no se publican cifras de tokens por segundo en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / plataforma |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-4bit (esta ficha) | 1,8 B | no disponible | 102 | Apache 2.0 | MLX safetensors 4 bits, Apple Silicon |
| tencent/Hy-MT3-1.8B (modelo base) | 1,8 B | no disponible | 102 | Apache 2.0 | safetensors sin cuantizar, multiplataforma |
| Alternativas de traducción de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon: al estar en formato MLX, no se puede cargar con vLLM, llama.cpp, TGI ni en GPU NVIDIA sin reconversión.
- La cuantización a 4 bits puede degradar la calidad de traducción respecto al modelo base sin cuantizar, especialmente en idiomas de bajos recursos o textos con terminología especializada; no se aportan métricas de esa pérdida.
- Riesgo de alucinación y de omisión o adición de contenido en traducciones largas, comportamiento habitual en modelos de este tamaño.
- Longitud de contexto no documentada: no se debe asumir una ventana amplia para documentos extensos sin verificar el límite real del modelo base.
- El pipeline registrado es text-generation, no translation; conviene validar la calidad con prompts y parámetros de muestreo adecuados (temperatura 0,7, top_p 0,6, top_k 20).
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar el archivo LICENSE.txt incluido y las condiciones del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es una conversión de terceros, no oficial de Tencent, por lo que su mantenimiento y validación no están garantizados.
- No se documentan salvaguardas específicas contra usos abusivos ni sesgos conocidos; la evaluación de sesgos queda a cargo del usuario.

## Enlaces

- Repositorio Hugging Face de esta variante: https://huggingface.co/illitan/Hy-MT3-1.8B-4bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Framework MLX: https://github.com/ml-explore/mlx
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
