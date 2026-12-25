# DanielSunYuan/atlas-tree-crowns-dinov3

## Resumen

Atlas (atlas-tree-crowns-dinov3) es un modelo de segmentación de instancias diseñado para detectar y delimitar la copa de árboles individuales en imágenes aéreas RGB. Lo desarrolla DanielSunYuan combinando un backbone congelado DINOv3 ViT-S/16 de Meta con un detector Mask R-CNN de Detectron2 alimentado por una pirámide de características de 128 canales entrenada específicamente para esta tarea.

El modelo resuelve un problema clásico de teledetección forestal y urbana: la separación de copas individuales en dosel, una tarea de segmentación de instancias (no semántica) que requiere distinguir objetos contiguos y solapados. A diferencia de los modelos de segmentación semántica, Atlas devuelve una máscara booleana independiente por cada copa detectada, junto con caja delimitadora y puntuación de confianza.

Su relevancia práctica reside en la reproducibilidad y la ligereza: el peso distribuido en `model.safetensors` ocupa 0,2 GB, contiene 26,7 millones de parámetros y la inferencia de ejemplo funciona en CPU sin GPU, sin claves API y sin pesos preentrenados externos. La demostración pública procesó 260 ventanas solapadas de la ortofoto 2022 de la ciudad de Vancouver y produjo 1.845 copas predichas en un mosaico de 40 hectáreas, sin reentrenamiento sobre esa imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 ViT-S/16 congelado como backbone + FPN de 128 canales + Detectron2 Mask R-CNN |
| Parametros totales | 26.686.630 (según metadatos del Hub; 238 tensores en `model.safetensors`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada limitada a teselas RGB de hasta 1024 px por lado) |
| Tipos de cuantizacion | No disponible (peso único en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; no hay etiquetas textuales) |
| Licencia | Otra (`other`), `license_name: dinov3`, sujeta al archivo LICENSE.md del repo |
| Formato de pesos | safetensors (`model.safetensors`), además del checkpoint original `checkpoint_002400.pth` |

## Arquitectura y entrenamiento

El backbone es el ViT-S/16 de la familia DINOv3 de Meta, mantenido en modo congelado durante el entrenamiento del detector. Sobre sus mapas de características se construye una pirámide de características entrenable de 128 canales que alimenta el detector Mask R-CNN de Detectron2: la RPN propone regiones candidatas y las cabezas de región puntúan y refinan las cajas y predicen una máscara binaria por instancia. Esto convierte la salida en segmentación de instancias real (una máscara por copa, con máscaras solapadas mantenidas por separado) en lugar de una única máscara semántica de vegetación.

El archivo `model.safetensors` empaqueta el backbone congelado y todas las capas entrenadas, con los mismos 238 tensores que `checkpoint_002400.pth`, pero sin estado del optimizador ni del entrenamiento. El checkpoint original se conserva para reproducibilidad. El repositorio no detalla el volumen de datos de entrenamiento, la composición del conjunto ni si hubo fases de refinamiento posteriores.

Los resultados publicados proceden de los splits de evaluación y test etiquetados del conjunto de entrenamiento; el autor advierte que existe solapamiento geográfico entre splits, lo que limita la extrapolación a localizaciones nuevas:

| Split | Mask AP | Mask AP50 |
|---|---:|---:|
| Evaluación | 17,25 | 41,77 |
| Test completo | 18,61 | 45,32 |
| Subconjunto de test geográficamente separado | 18,47 | 45,17 |

En el split de evaluación, la precisión fue del 51,2 % y el recall del 45,8 %, con un error absoluto medio en el recuento de copas de 6,34 por imagen.

## Capacidades

- Segmentación de instancias de copas de árboles sobre imágenes aéreas RGB: devuelve máscara binaria, caja delimitadora (en orden left, top, right, bottom) y puntuación de confianza por cada detección.
- Límite configurado de 300 instancias por tesela, controlable mediante umbral de puntuación (`--threshold`, 0,5 por defecto).
- Inferencia completamente offline, en CPU, sin claves API y sin descarga de pesos preentrenados adicionales.
- Ejecución reproducible mediante contenedor Docker con red deshabilitada (`--network none`) o instalación nativa en Python 3.11 con venv.
- Exportación de resultados en tres artefactos: `overlay.png` (cobertura predicha en verde), `predictions.json` (puntuaciones y cajas) y `masks.npy` (máscaras booleanas alineadas con el JSON).
- Procesa teselas RGB de hasta 1024 píxeles por lado.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües: es exclusivamente un modelo de visión por computador.

## Casos de uso

- Inventario urbano de arbolado: pasar ortofotos municipales por teselas y sumar las instancias para obtener un recuento de copas por barrio; encaja con el flujo de la demostración de Vancouver (260 ventanas, 1.845 copas en 40 ha) aunque sin georreferenciación integrada.
- Seguimiento multitemporal de cubierta arbórea: ejecutar el mismo checkpoint sobre ortofotos de años distintos con la misma resolución para comparar recuentos y superficies de copa entre campañas.
- Priorización de inspecciones de poda o riesgo: usar cajas y máscaras para localizar copas grandes o densas y generar listas de revisión para equipos de campo.
- Estimación de cobertura de dosel para planificación de sombra y confort térmico: la máscara por instancia permite agregar área de copa sobre parcelas y cruzar con capas catastrales.
- Validación de modelos de segmentación semántica: usar las instancias individuales como referencia cualitativa para comprobar si un modelo de cobertura vegetal fusiona o separa copas contiguas.
- Prototipado e investigación en teledetección sin GPU: el ejemplo corre en CPU con Docker, lo que permite integrar la inferencia en entornos de laboratorio o servidores modestos para experimentos de preprocesado.
- Generación de conjuntos de datos anotados asistidos: exportar `masks.npy` y `predictions.json` como anotaciones preliminares que después se revisan y corrigen manualmente.

## Benchmarks y rendimiento

| Split | Mask AP | Mask AP50 | Otras metricas |
|---|---:|---:|---|
| Evaluación | 17,25 | 41,77 | Precisión 51,2 %; recall 45,8 %; MAE de recuento 6,34 por imagen |
| Test completo | 18,61 | 45,32 | No disponible |
| Subconjunto de test geográficamente separado | 18,47 | 45,17 | No disponible |

No se publican comparativas frente a otros modelos de segmentación de copas en la información disponible.

## Requisitos de hardware

- Peso en disco: 0,2 GB de repositorio; `model.safetensors` con 26,7 millones de parámetros, aproximadamente 100 MB en FP32.
- VRAM estimada: inferior a 2 GB en FP32 para teselas de 512 × 512, ya que el backbone es ViT-S/16 y el detector opera con una FPN de 128 canales; no se han publicado mediciones oficiales de VRAM.
- GPU recomendadas: no se especifican; dado el tamaño, cualquier GPU de consumo moderna (por ejemplo, gama RTX 3060 o superior) es suficiente. El autor oficializa la ejecución en CPU, por lo que las GPU no son requisito.
- Cabe en GPU de consumo: sí, con margen amplio, aunque no se ofrece un listado validado.
- Despliegue: Docker (Linux x86-64 o Docker Desktop en modo contenedor Linux, WSL2 en Windows) y Python 3.11 nativo con venv; la build compila Detectron2 y requiere compilador C++ y conexión a internet. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La única referencia del autor es una ejecución de referencia en CPU sobre un recorte de 512 × 512 que devolvió 29 predicciones con umbral 0,5.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Entrada | Licencia | Comentarios |
|---|---|---|---|---|---|
| Atlas (atlas-tree-crowns-dinov3) | DINOv3 ViT-S/16 + Mask R-CNN | 26,7 M | Teselas RGB hasta 1024 px | DINOv3 (other) | Específico para copas; inferencia en CPU |
| Alternativas de segmentación de copas | No disponible | No disponible | No disponible | No disponible | No se han facilitado modelos comparables en la información de la búsqueda |

No hay datos suficientes en la información proporcionada para comparar parámetros, contexto o rendimiento frente a otros detectores de copas.

## Limitaciones y advertencias

- Precisión modesta: Mask AP de 17,25 en evaluación y 18,61 en test, con precisión del 51,2 % y recall del 45,8 %; el modelo puede omitir árboles, detectar otros objetos como copas o contar dos veces una misma copa.
- Los splits de evaluación y test presentan solapamiento geográfico, de modo que las métricas no garantizan el rendimiento en localizaciones nuevas.
- En la demostración de Vancouver no se midió precisión: el recuento de 1.845 copas en 40 ha es una salida del modelo, no una verdad de referencia validada.
- Errores esperables en dosel denso y en los bordes de las teselas.
- Límite de 300 instancias por tesela y de 1024 px por lado: imágenes mayores requieren teselado, eliminación de duplicados y georreferenciación, pasos que quedan fuera del ejemplo incluido.
- Las puntuaciones de confianza son estimaciones del modelo, no probabilidades calibradas.
- Licencia DINOv3: es necesario revisar `LICENSE.md` antes de usar o redistribuir el modelo; las condiciones pueden restringir el uso comercial.
- La imagen de ejemplo está sujeta a la Open Government Licence de Vancouver y el Ayuntamiento no respalda las predicciones.
- No es un modelo de lenguaje: no admite prompts textuales, tool calling ni razonamiento multi-paso.
- La arquitectura personalizada exige usar el cargador incluido; no es compatible con pipelines genéricos de transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DanielSunYuan/atlas-tree-crowns-dinov3
- Demo interactiva (Vancouver Trees): https://danielsunyuan.com/projects/yggdrasil/?view=vancouver-trees
- Repositorio DINOv3 de Meta: https://github.com/facebookresearch/dinov3
- Repositorio Detectron2: https://github.com/facebookresearch/detectron2
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Licencia del modelo: ./LICENSE.md (en el repositorio de Hugging Face)
- Licencia de datos de Vancouver: https://opendata.vancouver.ca/pages/licence/
