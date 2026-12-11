# ming0531/ForceEdit-SenseNova-U1.6-8B

## Resumen

ForceEdit es un adaptador LoRA de rango 16 (194 MB) diseñado para el modelo base SenseNova-U1.6-8B-MoT, un editor de imágenes unificado de tipo Mixture-of-Transformers (MoT) que opera sin VAE (VAE-free). Lo desarrolla el equipo liderado por Chia-Ming Lee y publicado en arXiv (2612.16323) bajo el título "ForceEdit: Scaling Multi-Turn Image Editing to 1,000 Turns". El adaptador implementa la técnica Debiased Self-Forcing (DSF) para resolver el problema del deterioro acumulativo en edición multi-turno: cuando se reinyectan píxeles reales en cada iteración, los modelos VAE-free sufren deriva de color y colapso visual progresivo.

El modelo aborda un problema concreto de producción: la edición iterativa de imágenes a lo largo de cientos de turnos manteniendo coherencia visual. Según la model card, ForceEdit reduce el LPIPS en la prueba LME-15 en un 93% (de 0,1118 a 0,0079) y eleva el PSNR en +17,7 dB (de 21,92 a 39,62 dB) frente al modelo sin adaptar, manteniendo un CLIP-I de 0,9618 y una calidad VLM de 5,00/5,00 tras 200 turnos.

Es relevante porque demuestra que es posible escalar la edición multi-turno a 1.000 iteraciones con latencia estable (681 ms/turno) y un consumo de VRAM de 33,5 GiB, un régimen que hasta ahora degradaba irreversiblemente la imagen. El adaptador se distribuye con licencia Apache 2.0 y se apila sobre el LoRA oficial de 8 pasos del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre base Mixture-of-Transformers (MoT) VAE-free con rectified flow |
| Parámetros totales | No disponible (el adaptador pesa 194 MB; el modelo base es de 8B) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`pytorch_lora_weights.safetensors` + `lora_meta.json`) |

## Arquitectura y entrenamiento

ForceEdit es un adaptador LoRA de rango 16 que se inyecta sobre SenseNova-U1.6-8B-MoT, un editor de imágenes unificado basado en Mixture-of-Transformers que trabaja en espacio de píxeles (VAE-free) mediante parches de píxel y rectified flow. La innovación central es Debiased Self-Forcing (DSF), una técnica de entrenamiento que corrige el sesgo acumulativo que aparece cuando el modelo se re-alimenta con sus propias salidas re-codificadas en píxeles reales. Sin esta corrección, cada turno introduce pequeñas desviaciones de color y textura que se amplifican hasta el colapso visual.

El adaptador se entrena para apilarse con el LoRA oficial de 8 pasos del modelo base (`SenseNova-U1.6-8B-MoT-LoRA-8step-v1.0.safetensors`) y se ejecuta bajo re-codificación en espacio de píxeles con PAB (Pixel-space Attention Bias) del repositorio oficial. La escala recomendada del LoRA DSF es 1,00. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Edición de imágenes multi-turno: mantiene coherencia visual a lo largo de hasta 1.000 turnos de edición iterativa.
- Edición image-to-image en espacio de píxeles sin VAE, lo que evita pérdidas de reconstrucción del codificador.
- Corrección de deriva de color y colapso visual acumulativo mediante Debiased Self-Forcing.
- Composición con el LoRA oficial de 8 pasos para generación rápida (8 pasos de muestreo).
- Integración con PAB (Pixel-space Attention Bias) para mejorar la fidelidad en la re-codificación de píxeles.
- Compatible con el pipeline `image-to-image` de Hugging Face y la librería PEFT.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo ni modalidades de audio o vídeo en la información disponible.

## Casos de uso

- Edición iterativa de producto en comercio electrónico: un operador puede refinar una foto de producto a lo largo de decenas de turnos (cambiar fondo, iluminación, encuadre) sin que la imagen acumule deriva de color, gracias al CLIP-I de 0,9618 mantenido tras 200 turnos.
- Postproducción fotográfica asistida: el modelo permite aplicar correcciones sucesivas (tono, contraste, eliminación de objetos) sobre la misma imagen manteniendo PSNR de 39,62 dB respecto a la referencia, adecuado para flujos de retoque profesional.
- Generación de variaciones controladas en estudios de diseño: partiendo de un render base, el equipo puede generar cientos de variantes mediante ediciones encadenadas con latencia estable de 681 ms por turno.
- Creación de datasets sintéticos de edición: investigadores pueden generar pares imagen-edición a gran escala con coherencia multi-turno, útil para entrenar otros modelos de edición.
- Prototipado rápido en demos interactivas: el Space de ZeroGPU permite probar ediciones encadenadas en vivo, adecuado para validación de conceptos antes de desplegar en producción.
- Automatización de flujos de aprobación creativa: un pipeline puede aplicar una secuencia de ediciones predefinidas (recorte, recoloreado, sustitución de fondo) y mantener la integridad visual a lo largo de todas las iteraciones sin intervención manual.

## Benchmarks y rendimiento

Resultados publicados en la model card para SenseNova-U1.6-8B-MoT, 8 pasos, con re-codificación en píxeles:

| Método | LME-15 PSNR ↑ | LME-15 LPIPS ↓ | LME-15 ΔE ↓ | T200 LPIPS ↓ | T200 CLIP-I ↑ | T200 DINO ↓ | VLM Q/P ↑ | Latencia |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Vanilla | 21,92 | 0,1118 | 8,15 | 0,7615 | 0,4457 | 0,9555 | — | 626 ms |
| Emu Edit (CVPR24) | 25,29 | 0,0570 | 3,42 | 0,4547 | 0,3563 | — | 1,75 / — | 621 ms |
| VAE-LFA* (pixel EMA) | 20,81 | 0,1266 | 9,92 | 0,7552 | 0,4440 | — | 1,75 / — | 607 ms |
| FreqEdit (CVPR26) | 22,49 | 0,1078 | 7,68 | 0,7736 | 0,4476 | — | 1,75 / — | 622 ms |
| DSF only | 31,86 | 0,0343 | 2,94 | — | — | — | — | 620 ms |
| PAB only (train-free) | 31,12 | 0,0215 | 2,19 | — | — | — | — | 685 ms |
| **ForceEdit (Ours)** | **39,62** | **0,0079** | **1,10** | **0,0634** | **0,9618** | **0,1907** | **5,00 / 4,00** | **681 ms** |

## Requisitos de hardware

- VRAM estimada para inferencia: 33,5 GiB según la model card, en configuración de 8 pasos con re-codificación en píxeles.
- GPU recomendadas: no se especifican modelos concretos; por el consumo de VRAM, se requiere una GPU con al menos 40 GB (A100 40GB, A100 80GB, H100) o una RTX 6000 Ada / RTX 4090 en configuraciones optimizadas no documentadas.
- No cabe en GPUs de consumo de 24 GB (RTX 4090) sin cuantización o técnicas de ahorro de memoria no descritas en la información disponible.
- Opciones de despliegue: PEFT + PyTorch con el repositorio oficial de ForceEdit (`scripts/train_sensenova.py`, `forceedit/pab.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a LLM, no a edición de imágenes).
- Latencia: 681 ms por turno según la model card; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | LME-15 PSNR ↑ | T200 CLIP-I ↑ | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| ForceEdit (este) | LoRA DSF sobre SenseNova-U1.6-8B-MoT | 39,62 | 0,9618 | Apache 2.0 | Hugging Face + GitHub |
| Emu Edit (CVPR24) | Editor de imágenes | 25,29 | 0,3563 | No disponible | No disponible |
| FreqEdit (CVPR26) | Editor de imágenes | 22,49 | 0,4476 | No disponible | No disponible |
| VAE-LFA (pixel EMA) | Baseline con VAE | 20,81 | 0,4440 | No disponible | No disponible |

ForceEdit supera a los tres comparables en PSNR y CLIP-I multi-turno según los datos de la model card. No se dispone de información sobre parámetros, contexto o licencia de los modelos comparados más allá de lo indicado.

## Limitaciones y advertencias

- El adaptador depende del modelo base SenseNova-U1.6-8B-MoT y del LoRA oficial de 8 pasos; no funciona de forma autónoma.
- Requiere ejecutarse bajo re-codificación en píxeles con PAB; su uso fuera de ese pipeline puede degradar los resultados.
- El consumo de 33,5 GiB de VRAM limita el despliegue a GPUs profesionales o de gama alta.
- No se documentan sesgos conocidos, riesgos de alucinación visual ni limitaciones idiomáticas en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales no detalladas en esta ficha.
- El adaptador tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- No se especifican limitaciones de contexto, resolución de imagen ni tipos de edición soportados más allá de los benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/ming0531/ForceEdit-SenseNova-U1.6-8B
- Modelo base: https://huggingface.co/sensenova/SenseNova-U1.6-8B-MoT
- Paper (arXiv): https://arxiv.org/abs/2612.16323
- Project page: https://ming053l.github.io/ForceEdit/
- Demo (Space): https://huggingface.co/spaces/ming0531/ForceEdit
- Colección HF: https://huggingface.co/collections/ming0531/forceedit-6b1a75d1be8386b11617dc6f
- Model zoo ForceEdit: https://huggingface.co/ming0531/ForceEdit
- Código (GitHub): https://github.com/ming053l/ForceEdit
