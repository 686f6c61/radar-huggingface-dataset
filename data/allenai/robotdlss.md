# allenai/RobotDLSS

## Resumen

RobotDLSS es un renderizador de difusión de un solo paso desarrollado por Ai2 (Allen Institute for AI) en colaboración con investigadores de la Universidad Tecnológica de Núremberg, Stanford, NUS y otros centros. Su función es convertir fotogramas de vídeo procedentes de simuladores de robótica en imágenes fotorrealistas que mantienen la alineación de píxeles con la simulación original y toman su apariencia de unas pocas fotografías de referencia de la escena real. Resuelve el problema del gap sim-to-real en el entrenamiento de políticas robóticas: permite entrenar con datos simulados que se transfieren mejor al robot físico, o evaluar políticas reales dentro del simulador.

El modelo combina dos componentes: un backbone transformer de aproximadamente 1.000 millones de parámetros (un codificador de parches DINOv3 ViT-L/16 más 18 bloques de atención) que permite a cada parche del fotograma simulado leer su apariencia desde las imágenes de referencia, y una cabeza de renderizado basada en FLUX.2 [klein] 4B, congelada y adaptada mediante LoRA y módulos adicionales, que genera el fotograma final en un único paso de difusión. El checkpoint publicado contiene 1.213.187.162 parámetros entrenados; el transformer FLUX.2 [klein] 4B y su VAE se descargan por separado.

Es relevante ahora porque aborda un cuello de botella clásico en robótica: la brecha de dominio entre simulación y realidad. Al no requerir texto ni entrada lingüística, y al preservar la geometría exacta de la simulación, se integra como una etapa más de una tubería de datos de simulación existente, sin reentrenar el simulador ni la política.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer (DINOv3 ViT-L/16 + 18 bloques de atencion) + cabeza de renderizado FLUX.2 [klein] 4B con LoRA; difusion de un solo paso |
| Parametros totales | 1.213.187.162 (checkpoint publicado; FLUX.2 [klein] 4B y VAE se descargan aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ninguno; entrada y salida son imagenes, sin texto |
| Licencia | DinoV3 license (otra), uso de investigacion y educativo segun las guias de Ai2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un diseno de dos etapas. La primera es un backbone transformer de unos 1.000 millones de parametros compuesto por un codificador de parches DINOv3 ViT-L/16 (preentrenado por Meta y ajustado junto al resto del modelo) y 18 bloques de atencion entrenados desde cero. Este backbone permite que cada parche del fotograma simulado consulte las imagenes de referencia para determinar su apariencia. La segunda etapa es una cabeza de renderizado construida sobre FLUX.2 [klein] 4B, cuyos pesos y VAE permanecen congelados; sobre ella se entrenan adaptadores LoRA y pequenos modulos adicionales que transforman las caracteristicas del backbone en el fotograma de salida en un unico paso de difusion.

El entrenamiento es de tipo supervisado image-to-image sobre pares de renders. La model card no detalla el numero de tokens ni la composicion exacta del dataset, aunque el conjunto de datos asociado (RobotDLSS-MolmoSpaces) esta publicado. La innovacion principal es el renderizado de un solo paso: frente a los procesos de difusion iterativos, genera el fotograma en una sola pasada, lo que resulta adecuado para producir video a velocidad util en tuberias de simulacion. El modelo no utiliza el prompt de texto de la cabeza FLUX.2.

## Capacidades

- Renderizado image-to-image de fotogramas simulados a fotorrealistas, con alineacion de pixeles respecto a la simulacion de entrada.
- Condicionamiento por referencias: toma la apariencia de la escena, el robot y los objetos a partir de unas pocas fotografias reales.
- Entrada multicamara: acepta vistas de una o varias camaras simultaneamente.
- Entrada opcional de profundidad, identificadores de instancia y poses de camara para mejorar la fidelidad geometrica.
- Salida de video a una tasa de fotogramas configurable (por ejemplo, 15 fps en el ejemplo de la model card).
- Difusion de un solo paso, lo que reduce el coste computacional frente a la difusion iterativa.
- No soporta texto: no hay entrada ni salida en lenguaje natural, ni tool calling, ni razonamiento multi-paso, ni capacidades de agente.

## Casos de uso

- Entrenamiento de politicas con datos simulados fotorrealistas: se renderizan las demostraciones del simulador con RobotDLSS y se entrenan politicas que luego se ejecutan en el robot real, reduciendo el gap sim-to-real gracias a la apariencia realista de las referencias.
- Evaluacion de politicas reales en simulacion: se sustituyen las imagenes del simulador por renders fotorrealistas para evaluar politicas entrenadas en el robot fisico dentro de un entorno simulado seguro y reproducible.
- Aumento de datasets de robotica: se generan variaciones visuales de una misma escena simulada cambiando las fotografias de referencia, ampliando la diversidad de apariencia sin modificar la geometria.
- Validacion de perceptores: se usan los renders para probar sistemas de vision (deteccion, segmentacion) en condiciones visuales realistas pero con etiquetas geometricas exactas procedentes de la simulacion.
- Investigacion en renderizado neuronal: sirve como banco de pruebas para estudiar condicionamiento por referencias y difusion de un solo paso en dominios con fuerte restriccion geometrica.
- Prototipado de escenas roboticas: se evalua rapidamente como se vera una configuracion de escena, robot y objetos en el mundo real antes de construirla fisicamente, usando fotos de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo pesa 9,7 GB e incluye el checkpoint de 1,21 mil millones de parametros; a ello se suma la descarga separada de FLUX.2 [klein] 4B y su VAE, por lo que el consumo total de memoria supera con holgura el del checkpoint publicado.
- GPU recomendadas: no especificadas en la model card. Por el tamano combinado (backbone de ~1B mas FLUX.2 [klein] 4B congelado), se orienta a GPU de datacenter tipo A100 o H100 para video a resolucion completa.
- Cabe en GPU de consumo: no confirmado; no disponible.
- Opciones de despliegue: la libreria propia `robotdlss` (con `RobotDLSS.from_pretrained`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El diseno de un solo paso de difusion busca reducir el coste frente a la difusion iterativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RobotDLSS | 1,21 mil millones (publicados) + FLUX.2 [klein] 4B congelado | Imagenes, profundidad, ids, poses | Renderizado sim-to-real image-to-image | DinoV3 license | Hugging Face, codigo y dataset publicos |
| FLUX.2 [klein] 4B | 4 mil millones | Texto e imagen | Generacion y edicion de imagen | Segun Black Forest Labs | Hugging Face |
| DINOv3 ViT-L/16 | No disponible | Imagen | Codificador de caracteristicas visuales | DinoV3 license | Hugging Face (Meta) |

No se dispone de datos de benchmarks para comparar el rendimiento de RobotDLSS con alternativas de renderizado sim-to-real. Los modelos de la tabla son los componentes base del propio modelo, no competidores directos de la misma tarea.

## Limitaciones y advertencias

- El modelo no procesa ni genera lenguaje natural; no sirve para tareas de texto, codigo o razonamiento.
- Requiere fotografias de referencia de la escena real; la calidad del render depende de su representatividad.
- No se publican benchmarks, por lo que el rendimiento cuantitativo frente a alternativas no puede verificarse.
- Licencia DinoV3: uso previsto para investigacion y educacion segun las guias de uso responsable de Ai2; conviene revisar las restricciones antes de un uso comercial.
- Depende de dos modelos base con licencias propias (FLUX.2 [klein] 4B de Black Forest Labs y DINOv3 de Meta), cuyas condiciones se aplican de forma adicional.
- Riesgo de artefactos o alucinacion visual en regiones con poca cobertura en las referencias o geometrias atipicas.
- La alineacion de pixeles se mantiene respecto a la simulacion, pero la fidelidad de apariencia depende de las referencias y puede introducir sesgos visuales del dominio de entrenamiento.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allenai/RobotDLSS
- Paper: https://arxiv.org/abs/2612.14021
- Sitio web del proyecto: https://allenai.github.io/RobotDLSS
- Codigo: https://github.com/allenai/RobotDLSS
- Dataset: https://huggingface.co/datasets/allenai/RobotDLSS-MolmoSpaces
- Modelo base (cabeza de renderizado): https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Modelo base (codificador de parches): https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Licencia DinoV3: https://github.com/facebookresearch/dinov3?tab=License-1-ov-file
- Guias de uso responsable de Ai2: https://allenai.org/responsible-use
- Sitio de Ai2: https://allenai.org
