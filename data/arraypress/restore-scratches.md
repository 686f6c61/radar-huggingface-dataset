# arraypress/restore-scratches

## Resumen

El modelo `arraypress/restore-scratches` es un detector de arañazos, pliegues y grietas para fotografías antiguas, empaquetado para el runtime Core AI de Apple. No es un modelo generativo de propósito general, sino un segmentador de imágenes especializado: recibe una imagen RGB de 512×512 píxeles y devuelve una máscara de probabilidad por píxel que indica dónde hay defectos que deben repararse. Forma parte de la cadena de restauración del proyecto `arraypress tools`, donde este detector identifica las zonas dañadas y un modelo LaMa posterior se encarga de rellenarlas.

El modelo deriva de los pesos del detector de arañazos del proyecto de Microsoft "Bringing Old Photos Back to Life", publicados bajo licencia MIT en su release v1.0. La conversión a Core AI la firma el autor `arraypress`, con verificación de paridad frente a la implementación original en PyTorch float32: las máscaras coinciden en al menos el 99,98 % de los píxeles y la mayor diferencia de probabilidad es de 0,034. El repositorio ocupa 0,1 GB y los pesos se distribuyen en formato float16.

Su relevancia es acotada pero clara: ofrece una pieza de la cadena de restauración de fotos antiguas lista para ejecutarse en Apple Silicon mediante Core AI, con una interfaz de un solo punto de entrada (`main`) y un grafo que ya incorpora la conversión a escala de grises y el escalado. No está pensado para inferencia genérica ni para tareas fuera de la detección de defectos en fotografías.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de detección (red convolucional de segmentación) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 512×512) |
| Tipos de cuantizacion | float16 (pesos y grafo); no se documentan otras |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT (© Microsoft Corporation) |
| Formato de pesos | grafo Core AI (`.coreai`/coreai-torch 0.4.4); pesos originales en `.pt` (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es una UNet de detección, copiada literalmente del detector del proyecto de Microsoft "Bringing Old Photos Back-to-Life" y exportada a Core AI mediante el script `Tools/export_scratch_detector.py` del repositorio `arraypress/swift-inpaint`, usando coreai-torch 0.4.4. El grafo tiene un único punto de entrada `main` que acepta un tensor `x` de forma `[1,3,512,512]` en RGB con valores en el rango 0…1, y produce `output` de forma `[1,1,512,512]` con la probabilidad de que cada píxel sea un arañazo. La conversión a escala de grises y el escalado están integrados dentro del grafo, de modo que el host solo debe trocear la imagen completa en teselas de 512 px con 64 px de solape.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens o imágenes procesadas, ni sobre si hubo ajuste fino con RLHF o DPO; la model card no lo detalla. La innovación técnica destacable es el empaquetado para Core AI con verificación de paridad numérica frente a PyTorch float32, lo que permite ejecutar el detector en Apple Silicon con una fidelidad prácticamente idéntica al original.

## Capacidades

- Detección de arañazos, pliegues y grietas en fotografías antiguas mediante segmentación por píxel.
- Salida de máscara de probabilidad con umbral recomendado de 0,4.
- Procesamiento por teselas: el host divide la imagen completa en teselas de 512 px con 64 px de solape.
- Conversión interna a escala de grises y escalado dentro del grafo, sin preprocesado adicional por parte del host.
- Ejecución en Apple Silicon mediante Core AI.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües, de texto, visión general, audio ni modo de pensamiento.

## Casos de uso

- Restauración de archivos fotográficos: el detector identifica las zonas dañadas de cada fotografía escaneada y genera una máscara que alimenta a un modelo de inpainting como LaMa para rellenarlas, reduciendo el trabajo manual de retoque.
- Digitalización de fondos históricos: en un pipeline por lotes, se tesela cada imagen de 512 px con solape de 64 px y se obtiene una máscara global de defectos para priorizar qué fotografías necesitan restauración.
- Aplicaciones de retoque fotográfico en macOS: al ejecutarse sobre Core AI en Apple Silicon, puede integrarse en una app de escritorio que detecte arañazos localmente sin enviar imágenes a la nube.
- Preprocesado antes de OCR sobre documentos antiguos: la máscara de defectos permite limpiar digitalizaciones de documentos con grietas o pliegues antes de pasarlas por un motor de reconocimiento de texto.
- Control de calidad en procesos de escaneado: el porcentaje de píxeles marcados como defecto sirve como métrica automática para decidir si un escaneado requiere una segunda pasada o restauración.
- Investigación en restauración de imágenes: sirve como componente de referencia para comparar detectores de defectos, con paridad verificada frente a la implementación original de PyTorch.

## Benchmarks y rendimiento

La model card reporta mediciones propias sobre 24 fotografías Kodak en escala de grises con arañazos y polvo dibujados, tras aplicar LaMa:

| Metrica | Antes | Despues |
|---|---|---|
| PSNR | 24,0 dB | 26,7 dB |
| LPIPS | 0,229 | 0,165 |

Además, se indica que en imágenes limpias el detector marca entre el 0,4 % y el 18 % de los píxeles (mediana del 2 %), y que el relleno en esas zonas cuesta 38 dB. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de segmentación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es pequeño (repositorio de 0,1 GB) y opera sobre teselas de 512×512 en float16, por lo que la huella de memoria es reducida.
- GPU recomendadas: no se documentan; el destino declarado es Apple Silicon mediante Core AI.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio y la resolución de entrada, aunque no se aportan cifras oficiales.
- Opciones de despliegue: runtime Core AI (coreai-torch 0.4.4); los pesos originales en PyTorch (`.pt`) pueden ejecutarse con el código de Microsoft "Bringing Old Photos Back to Life".
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| `arraypress/restore-scratches` | UNet de detección de arañazos (Core AI) | 512×512 RGB | MIT | Hugging Face, 0 descargas |
| Detector original de Microsoft "Bringing Old Photos Back to Life" | UNet de detección (PyTorch) | 512×512 | MIT | GitHub, release v1.0 |
| LaMa (inpainting) | Modelo generativo de relleno | Imagen + máscara | no disponible en esta ficha | Uso complementario, no sustituto |

No se dispone de datos de rendimiento comparables entre alternativas en la información proporcionada; la comparativa se limita a tipo, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en detección de defectos en fotografías; no sirve para generación de texto, código ni tareas generales.
- El umbral de probabilidad recomendado es 0,4; valores distintos pueden alterar la sensibilidad y generar falsos positivos o negativos.
- En imágenes limpias marca entre el 0,4 % y el 18 % de los píxeles (mediana del 2 %), lo que implica falsos positivos inevitables y un coste de relleno de 38 dB en esas zonas.
- El procesamiento por teselas con solape de 64 px puede producir artefactos en las costuras si el host no gestiona correctamente la composición.
- No se documentan sesgos conocidos ni riesgos de alucinación en el sentido de los modelos generativos, pero la máscara puede ser inexacta en fotografías con texturas que se confundan con arañazos.
- La licencia MIT permite uso comercial, pero los derechos de autor originales son de Microsoft Corporation y deben conservarse según el aviso de licencia.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni de mantenimiento continuado.
- No se dispone de información sobre idiomas ni sobre el conjunto de entrenamiento, lo que limita la evaluación de su comportamiento fuera de fotografías en escala de grises.

## Enlaces

- Hugging Face: https://huggingface.co/arraypress/restore-scratches
- Repositorio de conversión: https://github.com/arraypress/swift-inpaint
- Proyecto original de Microsoft: https://github.com/microsoft/Bringing-Old-Photos-Back-to-Life
