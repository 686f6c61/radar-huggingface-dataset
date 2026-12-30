# eastbean/GUAVA

## Resumen

GUAVA es un conjunto de pesos preentrenados para un sistema de reconstrucción y generación de avatares humanos basado en 3D Gaussian Splatting, publicado como espejo oficial en Hugging Face del repositorio de código abierto homólogo en GitHub del proyecto Pixel-Talk. El autor del artefacto en Hugging Face es eastbean, y el desarrollo del método corresponde al equipo del repositorio Pixel-Talk/GUAVA.

No se trata de un modelo de lenguaje ni de un modelo generativo de texto: es un checkpoint de red neuronal (formato PyTorch, `.pt`) orientado a representación 3D de cuerpos humanos, con dependencias explícitas de los modelos paramétricos SMPL-X y FLAME para la malla corporal y facial. El artefacto contiene un único checkpoint (`best_160000.pt`, correspondiente al paso de entrenamiento 160.000) empaquetado en un archivo ZIP de 739.089.581 bytes.

Su relevancia radica en que reproduce el lanzamiento original de Google Drive con integridad verificable mediante hash SHA-256, lo que facilita la reproducibilidad de resultados en investigación de avatares 3D y su descarga desde infraestructura estándar. No hay información en la model card sobre arquitectura interna, tamaño de parámetros, contexto (no aplica), licencia o idiomas; todos esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal basada en 3D Gaussian Splatting para avatares humanos (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | no disponible |
| Formato de pesos | checkpoint PyTorch (`.pt`) dentro de un ZIP; nombre `best_160000.pt` |
| Tamano del repositorio | 0,7 GB (ZIP de 739.089.581 bytes) |
| Dependencias externas | SMPL-X y FLAME (assets separados, no incluidos en el repositorio) |
| Hash SHA-256 del ZIP | 6942c9807fd262e59b1f090f5d578b95dd3bddf84461fda118398d61cd254e11 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Los tags del repositorio indican PyTorch, 3D Gaussian Splatting y human-avatar, lo que sitúa al sistema en la familia de representaciones de escenas y sujetos mediante gaussianas 3D entrenadas de forma diferenciable. El checkpoint corresponde al paso 160.000 (`best_160000.pt`), lo que sugiere un entrenamiento prolongado y una selección del mejor punto de control, pero no se especifican el número de parámetros, la composición del dataset, el número de tokens o imágenes de entrenamiento, ni si hubo fases de ajuste fino o de refinamiento con funciones de pérdida concretas.

Las dependencias declaradas (SMPL-X y FLAME) indican que el modelo se apoya en modelos paramétricos estándar del cuerpo humano completo y de la cara, respectivamente, para definir la estructura anatómica y la pose. La inferencia requiere clonar el repositorio de código y descargar esos assets por separado, por lo que el checkpoint no es autosuficiente. No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal o mecanismos de control temporal.

## Capacidades

- Representación y reconstrucción de avatares humanos 3D mediante 3D Gaussian Splatting, con soporte de la malla corporal y facial vía SMPL-X y FLAME.
- Uso como pesos preentrenados para investigación en síntesis de avatares y renderizado gaussiano.
- Ejecución en PyTorch sobre el código del repositorio Pixel-Talk/GUAVA, que define el pipeline de inferencia y evaluación.
- Integridad verificable: el ZIP incluye hash SHA-256 publicado para comprobar la descarga.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, soporte de tool calling, agentes ni multilingüismo, al no ser un modelo de lenguaje ni multimodal de texto.

## Casos de uso

- Investigación en avatares 3D: emplear `best_160000.pt` como pesos de referencia para reproducir los resultados del método GUAVA y comparar variantes del pipeline de entrenamiento o renderizado.
- Reconstrucción de sujetos humanos en 3D: aplicar el modelo a entradas de imagen o vídeo para obtener representaciones gaussianas de un cuerpo humano que puedan renderizarse desde nuevas vistas, apoyándose en SMPL-X para la pose corporal.
- Reconstrucción facial detallada: usar la dependencia FLAME para regiones faciales y completar la representación del avatar con gaussianas que capturen expresión y geometría facial.
- Integración en pipelines de creación de contenido digital: generar avatares gaussianos que se inserten posteriormente en escenas 3D existentes para visualización, previsualización o animación posterior.
- Benchmarking de representaciones 3D: utilizar el checkpoint como línea base fija contra la que medir técnicas de compresión de gaussianas, destilación o aceleración de renderizado, gracias al hash publicado que garantiza pesos idénticos entre experimentos.
- Reproducibilidad en entornos aislados: descargar el ZIP desde Hugging Face en clústeres o contenedores con acceso restringido a Google Drive, verificando el SHA-256 antes de descomprimir en `assets/GUAVA`.
- Evaluación de dependencias paramétricas: estudiar el impacto de distintos assets SMPL-X y FLAME en la salida del modelo, ya que esos ficheros se gestionan de forma separada al checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye métricas como PSNR, SSIM, LPIPS, FID ni comparativas con otros métodos de avatares 3D. Tampoco se documentan latencias ni throughput de renderizado o entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 0,7 GB, lo que da una cota inferior aproximada al volumen de los pesos, pero el consumo real depende de la arquitectura, la resolución de renderizado y el número de gaussianas, datos que no se publican.
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: no disponible; no se puede confirmar ni descartar sin datos de arquitectura y memoria de activaciones.
- Opciones de despliegue: el método requiere el repositorio Pixel-Talk/GUAVA y PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de este tipo. La única ruta documentada es la ejecución del código del proyecto tras descomprimir `checkpoints.zip` en `assets/GUAVA`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GUAVA (este repositorio) | 3D Gaussian Splatting para avatares humanos | no disponible | no aplica | no disponible | Hugging Face (espejo) y Google Drive |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se proporcionan en la información datos de otros métodos de avatares 3D ni de sus métricas, por lo que no es posible construir una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- La licencia no está declarada: no se puede asumir uso comercial ni redistribución sin consultar el repositorio de código fuente y el lanzamiento original.
- No es un modelo de lenguaje: no aplica longitud de contexto, tokenización, cuantización ni capacidades de razonamiento o tool calling.
- Los pesos no son autosuficientes: requieren el repositorio Pixel-Talk/GUAVA y los assets separados de SMPL-X y FLAME, cuyas licencias pueden tener restricciones propias (SMPL-X y FLAME se distribuyen bajo licencias específicas de sus autores, no incluidas aquí).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-30: no hay evidencia de validación comunitaria ni de soporte activo del espejo.
- No hay información sobre sesgos del dataset de entrenamiento, cobertura demográfica de los sujetos representados ni comportamiento fuera de la distribución de entrenamiento.
- El checkpoint corresponde a un único paso de entrenamiento (`best_160000.pt`); no se publican variantes, configuraciones ni curvas de entrenamiento que permitan diagnosticar sobreajuste.
- La ausencia de benchmarks impide estimar la calidad de reconstrucción o de renderizado frente a alternativas, por lo que cualquier uso en producción debería ir precedido de una evaluación propia.
- No se documentan dependencias de versión de PyTorch, CUDA ni del paquete de 3D Gaussian Splatting, lo que puede generar problemas de reproducibilidad en entornos nuevos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/eastbean/GUAVA
- Descarga directa del checkpoint: https://huggingface.co/eastbean/GUAVA/resolve/main/checkpoints.zip
- Repositorio de código y proyecto: https://github.com/Pixel-Talk/GUAVA
- Instrucciones del proyecto: https://github.com/Pixel-Talk/GUAVA#readme
- Lanzamiento original en Google Drive: https://drive.google.com/file/d/19_p1FUoJTHfb9t_S2_DpNta4nrwSXabl/view
