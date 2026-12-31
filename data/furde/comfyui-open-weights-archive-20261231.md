# furde/ComfyUI-Open-Weights-Archive-20261231

## Resumen

Repositorio de espejo (mirror) publicado por el usuario furde que recupera dos conjuntos de pesos originales de modelos de superresolucion de imagen sin modificar: `2xLiveActionV1_SPAN_490000.pth` (autor jcj83429) y `RealESRGAN_x2plus.pth` (autor Xintao Wang y colaboradores). No es un entrenamiento nuevo ni un modelo unificado: es un archivo de recuperacion de pesos para uso con ComfyUI u otros pipelines de restauracion de imagen. El tamano total del repositorio es de aproximadamente 0,1 GB.

Ambos archivos son checkpoints de redes neuronales orientadas al reescalado 2x de imagenes, con aplicaciones en restauracion de video de accion real y en superresolucion generica de fotografia. El repositorio incluye trazabilidad completa mediante `MANIFEST.json` y `SHA256SUMS`, lo que permite verificar la integridad de los pesos descargados.

Su relevancia es practica: facilita la recuperacion de checkpoints que pueden haber desaparecido de sus fuentes originales, con rutas de recuperacion y hashes SHA256 documentados. Al tratarse de un espejo que agrupa dos modelos con licencias distintas, no debe aplicarse una licencia unica a todo el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SPAN (para 2xLiveActionV1_SPAN) y Real-ESRGAN (para RealESRGAN_x2plus); detalles tecnicos internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no lenguaje) |
| Tipos de cuantizacion | no disponible; pesos en formato .pth de PyTorch |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | other; por archivo: CC BY-NC-SA 4.0 para 2xLiveActionV1_SPAN y BSD-3-Clause (repositorio de origen) para RealESRGAN_x2plus |
| Formato de pesos | PyTorch (.pth); checkpoints individuales con SHA256 en SHA256SUMS |

## Arquitectura y entrenamiento

El repositorio contiene dos modelos de superresolucion de imagen de dominio especifico. `2xLiveActionV1_SPAN_490000.pth` corresponde a un modelo SPAN (Simple and Efficient Single-Image Super-Resolution) destinado a material de accion real, con el numero 490000 indicando el paso de entrenamiento del checkpoint. `RealESRGAN_x2plus.pth` es la variante x2plus de Real-ESRGAN, una red generativa adversarial de superresolucion que combina un generador con discriminadores para restaurar detalles en imagenes degradadas.

No hay informacion en la model card sobre composicion del dataset de entrenamiento, numero de tokens o imagenes vistas, ni sobre tecnicas de alineacion o refuerzo (RLHF/DPO no aplica a este tipo de modelos). Las innovaciones tecnicas concretas de cada arquitectura deben consultarse en las fuentes originales enlazadas (OpenModelDB y el repositorio de Real-ESRGAN). No se ha realizado ningun reentrenamiento ni modificacion de los pesos: el autor indica explicitamente que son archivos originales sin modificar.

## Capacidades

- Superresolucion 2x de imagenes fijas con RealESRGAN_x2plus, orientada a fotografia y contenido generico.
- Restauracion y reescalado 2x de fotogramas de video de accion real con 2xLiveActionV1_SPAN.
- Carga directa en ComfyUI y pipelines PyTorch que acepten checkpoints .pth.
- Verificacion de integridad mediante hashes SHA256 y rutas de recuperacion en MANIFEST.json.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues propiamente dichas: es exclusivamente un modelo de procesamiento de imagen.
- No dispone de modo "thinking", vision por comprension semantica, audio ni otras modalidades.

## Casos de uso

- Restauracion de archivo fotografico: aplicar RealESRGAN_x2plus a escaneos de baja resolucion para duplicar su dimension resolutiva con recuperacion de detalle, adecuado para catalogo y conservacion digital.
- Mejora de fotogramas de video antiguo o comprimido: usar 2xLiveActionV1_SPAN sobre secuencias de accion real para reducir artefactos de compresion y aumentar la resolucion antes de montaje o distribucion.
- Enriquecimiento previo a impresion de pequeno formato: reescalar imagenes 2x como paso previo a interpolacion y preparacion de arte final en flujos con ComfyUI.
- Automatizacion en ComfyUI: integrar los checkpoints como nodos de upscaling dentro de grafos de generacion de imagen, por ejemplo para pasar de la salida de un modelo generativo a una resolucion final mayor.
- Recuperacion de pesos para investigacion reproducible: descargar los checkpoints con hashes verificados para replicar experimentos o comparativas de superresolucion sin depender de fuentes originales caidas.
- Auditoria de integridad en pipelines de produccion: usar SHA256SUMS y MANIFEST.json en scripts de descarga para comprobar que los binarios no han sido alterados antes de desplegarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; el repositorio ocupa aproximadamente 0,1 GB en disco, por lo que la huella de inferencia sera proporcional al tamano de los tensores de cada checkpoint y a la resolucion de la imagen procesada.
- GPU recomendadas: no disponible; por categoria, estos modelos de superresolucion suelen ejecutarse en GPUs NVIDIA consumer y profesionales (RTX 3060/4070/4090, A100, H100) con PyTorch y CUDA.
- Compatibilidad con GPU consumer: no confirmada por el autor; no hay datos de latencia ni throughput en la documentacion disponible.
- Opciones de despliegue: ComfyUI (uso principal indicado en el nombre del repositorio), PyTorch nativo, y cualquier runtime que cargue checkpoints .pth de los modelos SPAN y Real-ESRGAN. No se documenta soporte GGUF, Ollama, vLLM ni TGI, que no aplican a este tipo de modelos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Escala | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| 2xLiveActionV1_SPAN (jcj83429) | Superresolucion video accion real | 2x | CC BY-NC-SA 4.0 | Espejo en este repositorio y OpenModelDB | Uso no comercial; sin modificaciones |
| RealESRGAN_x2plus (Xintao Wang y col.) | Superresolucion generica | 2x | BSD-3-Clause (repositorio de origen) | GitHub oficial y este espejo | Requiere consultar la licencia original del archivo |
| Otros modelos de la serie Real-ESRGAN | Superresolucion generica | 2x, 3x, 4x | BSD-3-Clause segun release | Repositorio oficial de Real-ESRGAN | Comparativa de metricas no disponible en esta ficha |

No hay datos de benchmarks comparativos en la informacion disponible para cuantificar diferencias de PSNR, SSIM u opinion scores frente a alternativas.

## Limitaciones y advertencias

- No es un modelo unico ni unificado: agrupa dos checkpoints con licencias distintas y el autor advierte explicitamente que no debe aplicarse una sola licencia a ambos.
- Restriccion comercial importante: 2xLiveActionV1_SPAN esta bajo CC BY-NC-SA 4.0, por lo que no se permite uso comercial y exige atribucion y compartir igual en obras derivadas.
- Riesgo de alucinacion visual: como modelo de superresolucion, puede generar detalle plausible pero no real en zonas de baja informacion (caras, texto, texturas), lo que es relevante en contextos forenses o documentales.
- Sin modificaciones: los pesos son originales, por lo que heredan todas las limitaciones de las arquitecturas SPAN y Real-ESRGAN de sus respectivas fechas de entrenamiento.
- Repositorio con 0 descargas y 0 likes en la fecha de consulta: no hay evidencia de uso comunitario ni de verificacion independiente de los hashes por terceros.
- Sin documentacion de requisitos de hardware, latencia, formatos de entrada soportados ni limites de resolucion en la model card.
- Al ser un espejo de recuperacion, no hay garantia de mantenimiento ni de soporte por parte del autor original de los modelos.
- La model card no especifica idiomas ni dominios de imagen soportados, solo etiquetas genericas de super-resolucion y restauracion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/furde/ComfyUI-Open-Weights-Archive-20261231
- Fuente original de 2xLiveActionV1_SPAN: https://openmodeldb.info/models/2x-LiveActionV1-SPAN
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Release oficial de Real-ESRGAN v0.2.1: https://github.com/xinntao/Real-ESRGAN/releases/tag/v0.2.1
- Ficheros de integridad en el repositorio: MANIFEST.json y SHA256SUMS (incluidos en el propio repositorio de Hugging Face)
