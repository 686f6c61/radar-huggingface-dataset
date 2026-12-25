# brunojtfernandes/PILAR

## Resumen
PILAR (Pyramidal Inhibitory Lightweight Autoassociative Reconstruction) es un método de detección de anomalías visuales orientado a inspección industrial con restricciones de coste computacional, publicado en Discover Artificial Intelligence (2026) y desarrollado por brunojtfernandes. El repositorio de Hugging Face no distribuye pesos de un modelo generativo, sino el código fuente y la configuración necesarios para reproducir los experimentos del artículo sobre MVTec AD y VisA, además de un cargador que descarga checkpoints preentrenados por categoría desde un repositorio separado.

La propuesta reconstruye imágenes normales o características congeladas de un backbone preentrenado mediante un encoder piramidal compacto, inhibición lateral, un cuello de botella espacial y un decoder de reconstrucción. La puntuación de anomalía se obtiene como residual de reconstrucción. La variante Feature-PILAR-FCN emplea ResNet18 congelado en entrenamiento e inferencia y solo entrena las cabezas PILAR, lo que reduce el coste de ajuste.

Su relevancia radica en el enfoque "cost-constrained": busca resultados competitivos en MVTec AD y VisA con un pipeline ligero, entrenamiento únicamente con imágenes normales y despliegue viable en hardware modesto (CPU, MPS o GPU consumer). El paquete Python se denomina `lipnet`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder piramidal con inhibición lateral, cuello de botella espacial y decoder de reconstrucción; variante Feature-PILAR-FCN con backbone ResNet18 congelado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de 512×512 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de la model card; el modelo procesa imágenes, no texto) |
| Licencia | MIT para el código fuente; checkpoints de MVTec AD bajo CC BY-NC-SA 4.0 |
| Formato de pesos | no disponible (se distribuyen archivos de checkpoint verificados por SHA-256 dentro de archivos comprimidos; el repositorio principal contiene código fuente en `pilar-source.zip`) |

## Arquitectura y entrenamiento
PILAR aprende a reconstruir imágenes normales o características congeladas de un backbone preentrenado. El encoder es piramidal y compacto, incorpora inhibición lateral y comprime la representación mediante un cuello de botella espacial antes de un decoder de reconstrucción. La puntuación de anomalía es el residual de reconstrucción, y el modelo genera además mapas de anomalía de 256×256 para entradas de 512×512. En la variante Feature-PILAR-FCN, ResNet18 (pesos ImageNet-1K V1 de TorchVision) permanece congelado tanto en entrenamiento como en inferencia, y solo se entrenan las cabezas PILAR.

El entrenamiento utiliza exclusivamente imágenes normales. Los experimentos principales de MVTec AD y VisA se ejecutan con 10 épocas por categoría, tamaño de entrada 512×512, batch size 8 y 5 semillas (42–46 para la variante `main`; la semilla 42 para las variantes de ablación `no_inhibition`, `no_hard_loss`, `layer2_only` y `layer3_only`). La evaluación usa el checkpoint final y el split de test oficial. Los experimentos de referencia se ejecutaron en Apple MPS y los resultados pueden variar según hardware y versiones de librerías. No se indica en la información disponible el número de tokens ni detalles de RLHF/DPO, que no aplican a este tipo de modelo.

## Capacidades
- Detección de anomalías visuales no supervisada: entrena solo con imágenes normales y puntúa desviaciones como error de reconstrucción.
- Localización de defectos: devuelve mapas de anomalía de 256×256 además de una puntuación escalar por imagen.
- Inspección industrial en 15 categorías de MVTec AD (incluida la categoría `bottle` usada en el ejemplo de carga).
- Evaluación en VisA mediante los scripts de reproducción del artículo.
- Variantes de ablación configurables: sin inhibición, sin pérdida hard, solo capa 2 y solo capa 3.
- Backbone alternativo con características congeladas de ResNet18 (Feature-PILAR-FCN), con solo las cabezas entrenables.
- Inferencia en CPU, MPS o CUDA con selección explícita de dispositivo.
- No dispone de generación de texto, tool calling, capacidades de agente ni soporte multilingüe más allá de la etiqueta `en`.

## Casos de uso
- Inspección de piezas en línea de producción: el detector puntúa cada imagen de 512×512 y devuelve un mapa de anomalías que permite localizar el defecto y decidir el rechazo de la pieza. Es adecuado porque solo requiere imágenes normales para entrenar.
- Control de calidad en categorías MVTec AD: uso directo de los checkpoints preentrenados por categoría (15 disponibles) para prototipar un sistema de inspección sin entrenamiento propio.
- Evaluación comparativa de métodos de detección de anomalías: los scripts de reproducción y los resultados tabulares de referencia permiten validar implementaciones frente al artículo en MVTec AD y VisA.
- Despliegue en entornos con hardware limitado: al usar un encoder compacto y un backbone congelado, el pipeline es viable en CPU o Apple MPS, útil en plantas con equipos sin GPU dedicada.
- Investigación en aprendizaje autoasociativo: las ablaciones (inhibición lateral, pérdida hard, capas concretas) permiten estudiar el efecto de cada componente con una configuración reproducible (commit `0612c7d`).
- Integración en pipelines de visión existentes: la API `PilarDetector.from_pretrained` y `predict` devuelve puntuaciones y mapas con una interfaz mínima, lo que facilita conectarla a un sistema de adquisición de imágenes.
- Auditoría de reproducibilidad: el manifiesto `SOURCE_MANIFEST.json` con hashes y la verificación SHA-256 de los checkpoints permiten certificar que el modelo desplegado corresponde a la versión publicada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona resultados de referencia en MVTec AD y VisA y ablaciones por categoría, pero no incluye cifras concretas (AUROC, PRO u otras métricas) en la información proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el modelo se ejecuta en CPU con tensores float32 de entrada de 1×3×512×512 y también en MPS y CUDA.
- GPU recomendadas: no se especifican modelos concretos; el artículo y los scripts admiten `--device cuda`, `--device mps` y `--device cpu`.
- Cabe en GPU consumer: sí, el diseño está orientado a restricciones de coste y el backbone ResNet18 congelado es ligero, aunque no se publican cifras de memoria.
- Opciones de despliegue: inferencia directa con PyTorch a través del paquete `lipnet` (`PilarDetector`), con carga desde Hugging Face Hub o desde un checkpoint local sin dependencia del Hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.
- Requisitos de entorno: Python 3.12 para el entorno del artículo (`requirements-paper.txt`) y un entorno de compatibilidad probado por separado (`requirements.txt`); TorchVision aporta los pesos ResNet18 de ImageNet-1K V1.

## Comparativa con modelos similares
No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa de la categoría, PILAR se sitúa frente a otros métodos de detección de anomalías basados en reconstrucción y en características preentrenadas evaluados en MVTec AD y VisA, pero no se incluyen métricas que permitan compararlos.

## Limitaciones y advertencias
- El repositorio de Hugging Face contiene principalmente código fuente y configuración; los pesos se descargan desde el repositorio `brunojtfernandes/PILAR-MVTec-AD` y están sujetos a una licencia distinta.
- Los 135 checkpoints de MVTec AD se distribuyen bajo CC BY-NC-SA 4.0, lo que restringe el uso comercial de los pesos preentrenados aunque el código sea MIT. Verificar la licencia antes de un despliegue en producción.
- El entrenamiento solo con imágenes normales implica que el modelo puede fallar ante tipos de defecto no representados en la distribución normal o ante cambios de dominio (iluminación, cámara, material).
- Los resultados de referencia se obtuvieron en Apple MPS y pueden variar según hardware y versiones de librerías.
- El modelo está orientado a imágenes y etiquetado en inglés; no ofrece capacidades de texto, agentes ni multilingües.
- No se publican cifras de benchmarks ni de latencia en la información disponible, lo que impide estimar el rendimiento esperado sin ejecutar la reproducción.
- El repositorio tiene un tamaño de 0.0 GB y solo 12 descargas, lo que sugiere una adopción muy limitada y poca validación externa.
- La versión del código está fijada al commit `0612c7d`; el repositorio de GitHub es la fuente principal de desarrollo y puede divergir del archivo distribuido.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/brunojtfernandes/PILAR
- Repositorio de checkpoints: https://huggingface.co/brunojtfernandes/PILAR-MVTec-AD
- Configuración: https://huggingface.co/brunojtfernandes/PILAR/blob/main/config.json
- Código fuente (archivo): https://huggingface.co/brunojtfernandes/PILAR/resolve/main/pilar-source.zip?download=true
- Manifiesto de integridad: https://huggingface.co/brunojtfernandes/PILAR/resolve/main/SOURCE_MANIFEST.json
- Repositorio GitHub: https://github.com/bjtf/PILAR
- Commit de referencia: https://github.com/bjtf/PILAR/commit/0612c7d41547e0fb3910685fec77a6babac93f98
- Guía de reproducibilidad: https://github.com/bjtf/PILAR/blob/0612c7d41547e0fb3910685fec77a6babac93f98/REPRODUCIBILITY.md
- Artículo: https://doi.org/10.1007/s44163-026-02671-5
- Dataset MVTec AD: https://www.mvtec.com/research-teaching/datasets/mvtec-ad
- Dataset VisA: https://github.com/amazon-science/spot-diff
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
