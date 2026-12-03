# itslenoid/ltx-2.3-mlx-q4-comic-lora-fused-1x

## Resumen

LTX-2.3 MLX Q4 Comic (Fused 1.0x) es un checkpoint de generación de vídeo a partir de texto (text-to-video) derivado de LTX-2.3, el modelo de Lightricks, cuantizado a 4 bits para el framework MLX de Apple y con un LoRA de estilo cómic fusionado a fuerza 1.0x. Lo publica el usuario itslenoid como parte de una familia de cuatro variantes (adaptador LoRA suelto y tres checkpoints pre-fusionados a 1.0x, 1.5x y 2.0x) pensadas para inferencia directa en Apple Silicon.

El modelo resuelve un problema muy concreto: aplicar de forma estable una estética de ilustración de cómic a la generación de vídeo sin necesidad de gestionar adaptadores por separado ni de disponer de hardware NVIDIA. Al estar fusionado, el estilo se activa con la palabra clave `COMIC` en el prompt y no requiere cargar el LoRA aparte, lo que simplifica el despliegue en entornos locales de macOS.

La relevancia actual es doble: por un lado, demuestra el flujo de trabajo de cuantización MLX aplicado a modelos de vídeo de gran tamano (el repositorio ocupa 29,4 GB); por otro, ejemplifica el patrón de publicación de variantes fusionadas a distintas intensidades para que el usuario elija el equilibrio entre fidelidad de movimiento y estilización. La información disponible no detalla la arquitectura interna de LTX-2.3 ni el número de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LTX-2.3 de Lightricks, familia text-to-video) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (Q4) sobre MLX |
| Idiomas soportados | no disponible |
| Licencia | LTX-2 Community License Agreement |
| Formato de pesos | MLX (checkpoint cuantizado a 4 bits; repo de 29,4 GB) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna de LTX-2.3 en la información proporcionada: no se indica si es un transformer de difusión, un modelo híbrido ni su configuración de atención. Lo que sí se documenta es la cadena de derivación: se parte de `dgrauet/ltx-2.3-mlx-q4`, una cuantización a 4 bits en MLX del LTX-2.3 original, y sobre ella se entrena un LoRA de estilo cómic con el framework `project-kingmaker/visionary` usando el dataset `itslenoid/comic-illustration-dataset`.

La innovación práctica de esta variante es la fusión del adaptador en los pesos base a una intensidad de 1.0x, lo que elimina la necesidad de cargar el LoRA en tiempo de inferencia. La familia incluye además versiones fusionadas a 1.5x y 2.0x para estilización más agresiva, y un adaptador suelto para control flexible de la fuerza. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de texto (pipeline text-to-video) con estética de ilustración de cómic activada por la palabra clave `COMIC`.
- Estilización consistente: líneas de tinta marcadas, sombreado cel y sombras dramáticas, según los ejemplos de prompt de la model card.
- Control de movimiento y cámara mediante lenguaje natural (paneos, travelling, primeros planos), a partir de los ejemplos documentados.
- Inferencia local en Apple Silicon gracias al backend MLX y a la cuantización a 4 bits.
- Variantes de intensidad de estilo: 1.0x (equilibrada), 1.5x (marcada) y 2.0x (máxima), además del adaptador LoRA suelto.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni multilingüismo.

## Casos de uso

- Previsualización de storyboards de cómic: generar clips cortos con estética de viñeta para validar encuadres y ritmo antes de producir el arte final, usando el prompt con `COMIC` y descripciones de cámara.
- Prototipado de animáticas para series o cortos: crear secuencias de prueba con líneas de tinta y sombreado cel que sirvan de referencia al equipo de animación.
- Contenido para redes sociales con identidad visual de cómic: producir vídeos cortos estilizados de forma consistente gracias a la fusión a 1.0x, que evita tener que ajustar el LoRA en cada generación.
- Pruebas de concepto en estudios pequeños sin GPU NVIDIA: el checkpoint MLX Q4 permite iterar en un Mac con Apple Silicon, reduciendo la dependencia de infraestructura en la nube.
- Exploración de variantes de estilo: comparar las versiones 1.0x, 1.5x y 2.0x para elegir el grado de estilización adecuado a una campaña o proyecto concreto.
- Generación de material de referencia para ilustradores: clips con estética de novela gráfica que sirvan como inspiración o base para retocar manualmente.
- Investigación sobre fusión de LoRA en modelos de vídeo: el repositorio sirve como caso de estudio reproducible del efecto de la fuerza de fusión sobre el resultado final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 29,4 GB, por lo que se necesita al menos esa cantidad de memoria unificada libre para cargar los pesos en 4 bits; el consumo en ejecución será superior y no está documentado.
- Hardware objetivo: Apple Silicon con MLX; no se indica compatibilidad con CUDA ni con GPUs NVIDIA.
- GPU consumer: no se documenta compatibilidad con RTX 4090 u otras GPUs de consumo; el modelo está empaquetado para el backend MLX.
- Despliegue: librería `mlx`; descarga mediante `hf download` o `snapshot_download` de `huggingface_hub`. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Fuerza de estilo | Tamano de descarga | Licencia |
|---|---|---|---|---|
| itslenoid/ltx-2.3-mlx-q4-comic-lora | Adaptador LoRA | Ajustable (1.0x por defecto) | Menor (solo el adaptador) | LTX-2 Community License |
| itslenoid/ltx-2.3-mlx-q4-comic-lora-fused-1x (este) | Modelo fusionado | 1.0x (equilibrada) | 29,4 GB | LTX-2 Community License |
| itslenoid/ltx-2.3-mlx-q4-comic-lora-fused-1.5x | Modelo fusionado | 1.5x (marcada) | no disponible | LTX-2 Community License |
| itslenoid/ltx-2.3-mlx-q4-comic-lora-fused-2x | Modelo fusionado | 2.0x (máxima) | no disponible | LTX-2 Community License |
| dgrauet/ltx-2.3-mlx-q4 | Modelo base cuantizado | Sin estilo cómic | no disponible | LTX-2 Community License |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a otros modelos de generación de vídeo.

## Limitaciones y advertencias

- La licencia LTX-2 Community License Agreement impone condiciones específicas; es necesario revisar sus términos antes de cualquier uso comercial.
- El modelo está empaquetado exclusivamente para MLX y Apple Silicon; no es directamente utilizable en entornos CUDA o en servidores Linux con GPU NVIDIA.
- El estilo cómic está condicionado a incluir la palabra clave `COMIC` en el prompt; sin ella, el comportamiento estilístico no está garantizado.
- La fusión a 1.0x fija la intensidad del estilo: no permite ajustarla sin recurrir al adaptador LoRA suelto o a otra variante.
- No se documentan sesgos conocidos, tasas de alucinación visual ni limitaciones idiomáticas, pero al tratarse de un modelo de vídeo generativo existe riesgo de artefactos y de resultados que no se ajusten al prompt.
- El dataset de entrenamiento es de dominio específico (ilustración de cómic); el modelo puede degradar la calidad en otros estilos o contenidos.
- No hay información sobre el rendimiento en produccion, latencia ni estabilidad en ejecuciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/itslenoid/ltx-2.3-mlx-q4-comic-lora-fused-1x
- Adaptador LoRA suelto: https://huggingface.co/itslenoid/ltx-2.3-mlx-q4-comic-lora
- Variante fusionada 1.5x: https://huggingface.co/itslenoid/ltx-2.3-mlx-q4-comic-lora-fused-1.5x
- Variante fusionada 2.0x: https://huggingface.co/itslenoid/ltx-2.3-mlx-q4-comic-lora-fused-2x
- Modelo base cuantizado: https://huggingface.co/dgrauet/ltx-2.3-mlx-q4
- Dataset de entrenamiento: https://huggingface.co/datasets/itslenoid/comic-illustration-dataset
- Framework de fine-tuning: https://github.com/project-kingmaker/visionary
- Licencia LTX-2: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2
- Repositorio LTX-2 de Lightricks: https://github.com/Lightricks/LTX-2
