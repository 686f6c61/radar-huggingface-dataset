# Duckets/Arete-27B-Splash

## Resumen

Arete-27B-Splash es una distribucion cuantizada en 4 bits para MLX del modelo NousResearch/Arete-27B, un ajuste fino por SFT de alineamiento de valores sobre Qwen3.5-27B. El paquete lo publica el usuario Duckets y esta empaquetado especificamente para el runtime Splash (familia de modelos Qwen3.8-27B) y para LM Studio, incluyendo el sidecar de preparacion que empareja automaticamente el draft de decodificacion especulativa DFlash2 de Inco AI.

El modelo conserva la arquitectura del original: 64 capas, capacidad de vision (pipeline image-text-to-text) y un total de 27.356.728.560 parametros. La contribucion practica de este repo no es el entrenamiento, sino la conversion: un checkpoint MLX 4-bit con cuantizacion afines y tamano de grupo 64, generado con mlx_vlm a partir de la fuente en BF16.

Es relevante ahora porque permite ejecutar un modelo de 27B con vision y contexto largo en hardware Apple Silicon con un rendimiento declarado de aproximadamente 114 tokens por segundo en decodificacion a contexto completo de 256K, algo que con pesos BF16 seria inviable en equipos de consumo. La licencia Apache-2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con vision (familia Qwen3.8-27B, 64 capas) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 256K (segun verificacion del autor a contexto completo) |
| Tipos de cuantizacion | 4-bit afines, grupo 64 (MLX); fuente BF16 |
| Idiomas soportados | ingles (etiqueta `en` en la model card); resto no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX 4-bit), sidecar `splash-prep.json` |

## Arquitectura y entrenamiento

El modelo subyacente, NousResearch/Arete-27B, es un ajuste fino supervisado (SFT) de alineamiento de valores sobre Qwen3.5-27B, que la model card situa en la familia Splash Qwen3.8-27B con 64 capas y soporte de vision. Se trata de un transformer denso, no de una arquitectura MoE, con torre de vision integrada para entrada image-text-to-text.

Este repositorio concreto no aporta entrenamiento adicional: es una conversion de pesos. El checkpoint se genero con mlx_vlm desde el BF16 original aplicando cuantizacion 4-bit afines con tamano de grupo 64. El paquete incluye el emparejamiento automatico con el draft DFlash2 (`incoai/Qwen3.8-27B-DFlash2`), lo que habilita decodificacion especulativa en el runtime Splash. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento aritmetico basico y verificable (el autor reporta comprobaciones como 17 x 23 = 391 y raiz de 169 = 13).
- Comprension de imagenes (image-text-to-text): identificacion de contenido en imagenes, verificado con una imagen de color solido.
- Soporte de contexto largo de hasta 256K tokens.
- Decodificacion especulativa mediante el draft DFlash2 emparejado automaticamente por Splash.
- Integracion con LM Studio mediante runtime Splash o motor MLX.
- Tool calling, function calling y capacidades de agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: la etiqueta declara solo ingles; no disponible para otros idiomas.

## Casos de uso

- Analisis de documentos extensos con imagenes intercaladas: con 256K tokens de contexto puede procesar informes, contratos o manuales completos junto con sus figuras en una sola pasada, sin trocear el material.
- Asistente local en Apple Silicon: al ser un checkpoint MLX 4-bit, encaja en flujos de trabajo de escritorio con LM Studio, lo que permite conversaciones privadas sin enviar datos a la nube.
- Procesamiento por lotes de capturas y formularios: la torre de vision permite extraer informacion de imagenes en pipelines automatizados ejecutados en local.
- Prototipado rapido de aplicaciones conversacionales: el despliegue via `splash serve` o LM Studio reduce la friccion para validar ideas antes de invertir en infraestructura GPU.
- Razonamiento verificable en tareas de calculo sencillo: util como asistente de comprobacion en entornos educativos o de validacion de operaciones aritmeticas.
- Evaluacion de tecnicas de decodificacion especulativa: el emparejamiento con DFlash2 lo convierte en un banco de pruebas practico para medir aceleraciones de inferencia en MLX.
- Base para ajustes finos posteriores: la licencia Apache-2.0 y el formato estandar safetensors permiten reutilizarlo como punto de partida en proyectos derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento aportado por el autor es una medicion en un Apple M5 Max con 128 GB de memoria unificada: aproximadamente 114 tokens por segundo en decodificacion con Splash 1.7.3 a contexto completo de 256K.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repo ocupa 49,5 GB, coherente con un checkpoint 4-bit de 27B; se recomienda al menos 64 GB de memoria unificada para margen operativo.
- Hardware verificado: Apple M5 Max con 128 GB, con rendimiento de aproximadamente 114 tok/s en decodificacion.
- GPU NVIDIA: no disponible; el formato es MLX y esta orientado a Apple Silicon.
- Cabe en GPU de consumo: no disponible para CUDA; en Apple Silicon requiere configuraciones de gama alta con memoria unificada amplia.
- Opciones de despliegue: Splash CLI (`splash serve --model Duckets/Arete-27B-Splash`) y LM Studio con runtime Splash o motor MLX. vLLM, llama.cpp, Ollama y TGI no estan indicados en la informacion disponible.
- Latencia y throughput: aproximadamente 114 tok/s de decodificacion en M5 Max a 256K de contexto; no hay datos de prefill ni de otros equipos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato y disponibilidad |
|---|---|---|---|---|---|
| Duckets/Arete-27B-Splash | 27,36B | 256K | Si | Apache-2.0 | MLX 4-bit, Hugging Face |
| NousResearch/Arete-27B | 27B (no disponible el detalle exacto) | no disponible | Si | no disponible | BF16, Hugging Face |
| Duckets/Arete-27B-MLX-4bit | 27,36B | 256K | Si | Apache-2.0 | MLX 4-bit, sin sidecar Splash |

La comparacion se limita a las variantes del mismo modelo base, ya que no se dispone de datos de benchmarks ni de especificaciones de alternativas de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- No hay benchmarks publicados, por lo que no es posible comparar su calidad frente a modelos de tamano similar con rigor.
- El aviso de la model card indica que los paquetes legacy ya no son compatibles con LM Studio ni con Splash actual; es necesario usar Splash 1.3.1 o superior.
- Existe un problema conocido de visibilidad en LM Studio: el modelo puede no aparecer en la biblioteca tras la descarga y requiere renombrar la carpeta local para listarse correctamente.
- La cuantizacion 4-bit introduce perdida de precision respecto al BF16 original; no se han publicado evaluaciones de esa degradacion.
- El modelo base es un ajuste de alineamiento de valores, no un modelo especializado en codigo o matematicas avanzadas; las verificaciones reportadas son aritmetica basica.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, aplicable como en cualquier modelo generativo.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base NousResearch/Arete-27B, cuyo detalle de licencia no se especifica en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Duckets/Arete-27B-Splash
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Variante MLX sin sidecar Splash: https://huggingface.co/Duckets/Arete-27B-MLX-4bit
- Draft de decodificacion especulativa: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
