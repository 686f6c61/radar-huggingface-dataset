# DaraV/UniBody

## Resumen

UniBody es un modelo de recuperación de malla humana 3D de cuerpo completo (cuerpo, manos y pies) a partir de una sola imagen, desarrollado por el Embedded Systems Laboratory (ESL) de la EPFL (Dara Varam, Taraneh Aminosharieh Najafi y David Atienza). Se construye como un fine-tuning por destilación de conocimiento de Facebook SAM 3D Body (encoder DINOv3 ViT-H+) y de su versión acelerada Fast SAM 3D Body, y sustituye el esquema de tres recortes de alta resolución, dos decodificadores y una fusión de muñecas escrita a mano por reglas por un único decodificador que lee un recorte de cuerpo de 448 px y dos recortes de mano de 160 px.

El modelo resuelve el cuello de botella de latencia de SAM 3D Body en escenarios con muchas personas: reduce los tokens de visión por persona de 3.072 a 984 (aproximadamente un tercio) y elimina el segundo decodificador y la regla de fusión. Según el autor, es 1,8 veces más rápido que Fast SAM 3D Body con una persona y 3,1 veces más rápido con 16 personas (8,9 y 7,5 veces más rápido que SAM 3D Body), con un consumo energético de GPU entre 2,3 y 3,3 veces menor, y se mantiene dentro de un margen fijo respecto a su profesor en las 20 métricas evaluadas sobre cinco benchmarks.

Es relevante ahora porque demuestra que la destilación sin etiquetas sobre imágenes de COCO y MPII permite acelerar sustancialmente un modelo de reconstrucción 3D de referencia sin perder precisión medible, algo directamente aplicable a pipelines de visión por computador en producción. El checkpoint pesa 889 M de parámetros y ocupa 1,9 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder DINOv3 ViT-H+ de SAM 3D Body con un único decodificador de cuerpo que atiende los tokens de tres recortes (cuerpo y dos manos); sin decodificador de manos ni fusión de muñecas |
| Parametros totales | 889 M en el checkpoint (880 M en encoder y decodificador; 920 M en SAM 3D Body) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión); 984 tokens de visión por persona, frente a 3.072 del profesor |
| Tipos de cuantizacion | No disponible (el autor menciona ejecución del decodificador en bf16 con `--fast`, no cuantizaciones publicadas) |
| Idiomas soportados | No disponible (modelo de imagen a 3D, sin componente de texto) |
| Licencia | SAM License y DINOv3 License (heredadas de SAM 3D Body y de su encoder DINOv3) |
| Formato de pesos | Checkpoint PyTorch (`unibody.pt`) que se carga sobre el checkpoint de `facebook/sam-3d-body-dinov3` |

## Arquitectura y entrenamiento

UniBody parte del encoder DINOv3 ViT-H+ y del decodificador de cuerpo de SAM 3D Body. Para cada persona detectada, codifica un recorte de cuerpo de 448 × 448 px y dos recortes de mano de 160 × 160 px, y alimenta todos sus tokens (984 en total) al decodificador de cuerpo, cuyas queries ya cubren las manos. De este modo desaparecen el decodificador de manos independiente y la regla fija de fusión de muñecas de Fast SAM 3D Body. Los únicos parámetros nuevos son dos embeddings de escala aprendidos por región, de unos 8.000 pesos. La localización de las personas y de las muñecas se obtiene con un detector de pose externo (YOLO11 pose).

El entrenamiento es una autodestilación sin etiquetas a partir de Fast SAM 3D Body sobre imágenes de COCO y MPII, sin usar sus anotaciones. Como el estudiante arranca de los pesos del profesor, basta un ajuste fino corto sobre imágenes no etiquetadas para igualarlo. La salida por persona es una malla Momentum Human Rig (MHR) de 18.439 vértices en espacio de cámara y en metros, 70 keypoints 3D y 2D y la traslación de cámara.

## Capacidades

- Recuperación de malla humana 3D de cuerpo completo (cuerpo, manos y pies) desde una única imagen, para todas las personas detectadas a la vez.
- Estimación de pose humana whole-body con 70 keypoints 3D y 2D, incluida pose de manos.
- Salida en formato Momentum Human Rig (MHR): 18.439 vértices, caras, keypoints y matriz intrínseca de cámara estimada (distancia focal igual a la diagonal de la imagen, punto principal en el centro).
- Procesamiento en lote de múltiples personas en una misma fotografía.
- Ejecución acelerada con compilación del modelo y decodificador en bf16 (`--fast`) y ejecución en CPU (`--device cpu`).
- Integración con detección de personas y muñecas mediante YOLO11 pose (`yolo11m-pose.pt`).
- No dispone de capacidades de texto, tool calling, agentes, visión general ni audio: es un modelo especializado de imagen a 3D.

## Casos de uso

- Análisis de multitudes en vídeo: al reconstruir a todas las personas de una escena en un solo lote y ser 3,1 veces más rápido que Fast SAM 3D Body con 16 personas, permite procesar fotogramas de aforo, estadios o transporte público sin cuello de botella.
- Creación de avatares y contenido 3D: a partir de una foto de usuario se obtiene una malla MHR completa con manos y pies, utilizable en motores de renderizado o herramientas de pruebas de ropa virtual.
- Teleoperación y captura de movimiento sin marcadores: los 70 keypoints 3D y la malla por persona sirven para estimar la pose de un operador desde una sola cámara RGB.
- Entrenamiento de robótica y simulación: la malla en metros y en espacio de cámara, junto con la traslación de cámara, facilita la generación de datos sintéticos de interacción humana en simuladores.
- Seguridad y ergonomía industrial: estimación de posturas en entornos de trabajo a partir de cámaras fijas, con menor consumo energético de GPU que SAM 3D Body, lo que abre la puerta a despliegues en nodos con GPU modesta.
- Investigación en visión por computador: modelo destilado sin etiquetas que sirve como referencia rápida para comparar métodos de reconstrucción 3D humana y para experimentos de destilación eficiente.
- Integración en pipelines de vídeo casi en tiempo real: 58 ms por persona según el autor, frente a 106 ms de Fast SAM 3D Body y 490 ms de SAM 3D Body, dentro de los presupuestos de latencia de aplicaciones interactivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks detallados (tablas con MMLU, HumanEval u otras métricas) en la información disponible. El autor declara que UniBody se mantiene dentro de un margen pequeño y fijo respecto a Fast SAM 3D Body, o lo supera, en las 20 métricas evaluadas sobre cinco benchmarks, sin especificar los valores numéricos.

Datos de rendimiento publicados en la model card:

| Metrica | UniBody | Fast SAM 3D Body | SAM 3D Body |
|---|---|---|---|
| Latencia por persona | 58 ms | 106 ms | 490 ms |
| Aceleracion con 1 persona | 1,8x | - | - |
| Aceleracion con 16 personas | 3,1x | - | 7,5x |
| Consumo energetico GPU | 2,3x a 3,3x menor | - | - |
| Tokens de vision por persona | 984 | 3.072 | 3.072 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El checkpoint ocupa 1,9 GB en disco con 889 M de parámetros; en bf16 el modelo en memoria rondaría los 2 GB de pesos, pero el autor no publica cifras de VRAM.
- GPU recomendadas: no disponible de forma explícita; el autor indica que el `--fast` se probó con CUDA y bf16, y que se requiere Python 3.12 y una GPU CUDA (o CPU, lento).
- Cabe en GPU de consumo: no disponible. Por el tamaño (889 M) la inferencia en bf16 sería plausible en GPU de consumo, pero no hay confirmación del autor.
- Opciones de despliegue: repositorio oficial con `demo.py` basado en PyTorch y torchvision; requiere además el checkpoint gated `facebook/sam-3d-body-dinov3` y YOLO11 pose. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este modelo.
- Latencia y throughput: 58 ms por persona según el autor con `--fast` (compilación y decodificador en bf16); la primera llamada tarda aproximadamente un minuto por compilación. No se publica throughput global.

## Comparativa con modelos similares

| Modelo | Parametros | Tokens de vision por persona | Latencia por persona | Tokens/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| UniBody | 889 M | 984 | 58 ms | No aplica | SAM License + DINOv3 License | Hugging Face (DaraV/UniBody) y GitHub |
| Fast SAM 3D Body | No disponible en la info | 3.072 | 106 ms | No aplica | Heredada de SAM 3D Body | GitHub de Fast SAM 3D Body |
| SAM 3D Body | 920 M encoder y decodificador | 3.072 | 490 ms | No aplica | SAM License + DINOv3 License | Hugging Face (facebook/sam-3d-body-dinov3, gated) |
| SMPLer-X-B | No disponible | No disponible | Aparece en la animacion comparativa sin cifra | No aplica | No disponible | No disponible |

## Limitaciones y advertencias

- Depende de dos artefactos externos: el checkpoint gated `facebook/sam-3d-body-dinov3` (es necesario aceptar su licencia en Hugging Face) y un detector de pose YOLO11 para localizar personas y muñecas. Un fallo del detector degrada el resultado.
- La licencia SAM License y DINOv3 License condiciona el uso comercial; deben revisarse antes de cualquier despliegue comercial. La DINOv3 License impone restricciones adicionales por derivar de un encoder de Meta.
- No es un modelo de texto: no soporta idiomas, tool calling, agentes ni multi-step reasoning.
- La malla se entrega en espacio de cámara y en metros con una cámara asumida (focal igual a la diagonal, punto principal central); no hay calibración real de intrínsecos.
- El entrenamiento por destilación sin etiquetas puede heredar los sesgos y errores del profesor Fast SAM 3D Body en oclusiones, poses extremas o manos muy pequeñas.
- No se han publicado cifras de VRAM ni de consumo energético absoluto; las cifras de aceleración y ahorro energético son relativas a SAM 3D Body y Fast SAM 3D Body.
- El modo `--fast` requiere compilación previa; las primeras llamadas tardan aproximadamente un minuto.
- La ejecución en CPU es posible pero lenta.

## Enlaces

- Hugging Face: https://huggingface.co/DaraV/UniBody
- Paper (arXiv:2612.24195): https://arxiv.org/abs/2612.24195
- Project page: https://daravaram.github.io/UniBody/
- Codigo: https://github.com/DaraVaram/UniBody
- Modelo base (gated): https://huggingface.co/facebook/sam-3d-body-dinov3
- Fast SAM 3D Body: https://github.com/yangtiming/Fast-SAM-3D-Body
- Momentum Human Rig (MHR): https://github.com/facebookresearch/MHR
- YOLO11 pose: https://github.com/ultralytics/assets/releases/download/v8.3.0/yolo11m-pose.pt
