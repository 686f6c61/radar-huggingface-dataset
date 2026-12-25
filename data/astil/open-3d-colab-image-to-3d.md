# AstiL/open-3d-colab-image-to-3d

## Resumen

`AstiL/open-3d-colab-image-to-3d` no es un modelo de pesos en sentido estricto, sino un repositorio de pipelines y notebooks de Google Colab listos para ejecutar que orquestan ocho modelos open-weight de generacion 3D a partir de imagen: BLIP-3D, Apple FLiTo, Microsoft TRELLIS.2-4B, Tencent Hunyuan3D 2.1, Hi3DGen, PartCrafter, TripoSR y SPAR3D. Lo publica el usuario AstiL bajo licencia `other` y su proposito es reducir la friccion de despliegue: deteccion automatica de GPU (H100, A100, G4, L4, T4), perfiles de inferencia por hardware y autenticacion con token de Hugging Face.

El repositorio resuelve un problema practico muy concreto: cada uno de esos modelos 3D tiene requisitos de VRAM, backend de atencion y modo de offload distintos, y la mayoria de usuarios fracasa al intentar ejecutarlos en Colab sin una configuracion ajustada. Aqui se ofrece una matriz de compatibilidad GPU-modelo y ficheros YAML de perfil por GPU. La relevancia actual radica en que la generacion image-to-3D de codigo abierto ha madurado hasta modelos de 4B parametros (TRELLIS.2-4B) con resolucion de voxel de hasta 1536³, y este tipo de repositorios facilita su evaluacion rapida.

No se dispone de informacion sobre arquitectura propia, numero de parametros agregados, longitud de contexto ni idiomas, ya que el repositorio no entrena ni publica pesos propios: agrega pesos de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de orquestacion; agrega modelos 3D de terceros) |
| Parametros totales | No disponible (el mayor modelo referenciado es TRELLIS.2-4B, 4B parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no aplica; pipeline image-to-3D) |
| Tipos de cuantizacion | No disponible (los perfiles usan dtype fp16 y modos de offload) |
| Idiomas soportados | No disponible |
| Licencia | other (cada modelo upstream mantiene su propia licencia) |
| Formato de pesos | No disponible (los notebooks descargan pesos de los repos upstream en Hugging Face) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura de red neuronal propia. Su contenido se organiza en tres componentes: `notebooks/`, con cuadernos `.ipynb` de Colab por modelo; `configs/gpu_profiles.yaml` y `configs/profiles/<GPU>.yaml`, con perfiles de inferencia por GPU que fijan dtype, backend de atencion, modo de offload y resolucion maxima de voxel; y `scripts/gpu_selector.py`, un helper en Python para deteccion de GPU y carga de perfil.

Los modelos orquestados cubren enfoques tecnicos diversos: reconstruccion sub-segundo (TripoSR, <0.5 s; SPAR3D, ~0.7 s), generacion one-step (Apple FLiTo, ~0.2 s), representacion O-Voxel a 4B parametros (TRELLIS.2), generacion a nivel de partes (PartCrafter, con 2048 tokens por parte en H100/A100 y 1024 en T4), shape mas pintado PBR (Hunyuan3D 2.1) y normal/geometria de alta fidelidad (Hi3DGen). No se proporcionan datos sobre tokens de entrenamiento, composicion de datasets ni uso de RLHF o DPO, porque el repositorio no entrena modelos.

## Capacidades

- Generacion 3D a partir de una imagen (image-to-3D) mediante ocho pipelines distintos.
- Reconstruccion rapida de malla o geometria en menos de un segundo con TripoSR y SPAR3D.
- Generacion one-step de alta velocidad con Apple FLiTo (~0.2 s en H100/A100/G4/L4).
- Generacion de volumen O-Voxel a resoluciones de 512³, 1024³ y 1536³ con TRELLIS.2-4B.
- Generacion de forma mas textura PBR con Hunyuan3D 2.1.
- Generacion a nivel de partes y escenas con PartCrafter.
- Entrada multi-vista en el caso de BLIP-3D.
- Deteccion automatica de GPU (H100, A100, G4, L4, T4) y seleccion de perfil de inferencia.
- Autenticacion con Hugging Face mediante `google.colab.userdata`, `/dev/shm/.env` o la variable `HF_TOKEN`.
- No se documentan capacidades de texto, codigo, matematicas, tool calling, agentes, vision general ni audio.

## Casos de uso

- Prototipado rapido de assets 3D en Colab: un desarrollador sube una imagen y obtiene una malla con TripoSR en menos de 0.5 s en H100/A100/G4/L4/T4, util para validar ideas antes de invertir en infraestructura propia.
- Evaluacion comparativa de modelos image-to-3D: la matriz de compatibilidad GPU-modelo permite ejecutar el mismo input en BLIP-3D, TRELLIS.2, Hi3DGen y Hunyuan3D 2.1 y comparar calidad y tiempos sin montar entornos individuales.
- Generacion de activos para videojuegos o AR con partes separadas: PartCrafter produce geometria a nivel de partes (hasta 2048 tokens por parte en H100/A100), adecuado para objetos articulados o escenas descomponibles.
- Reconstruccion de alta fidelidad para impresion 3D o CAD inverso: TRELLIS.2-4B con resolucion de voxel de 1024³ o 1536³ en H100 permite obtener geometria detallada a partir de una sola fotografia.
- Texturizado PBR de productos para comercio electronico: Hunyuan3D 2.1 con shape mas PBR paint en H100/A100/G4/L4 genera modelos texturizados listos para visores web.
- Ejecucion en hardware limitado: los perfiles para T4 (por ejemplo, TripoSR con ~6 GB de VRAM, Hunyuan3D 2.1 en modo shape-only con 10 GB, o SPAR3D con `--low-vram-mode`) permiten trabajar en Colab gratuito o GPUs de gama baja.
- Integracion en pipelines de investigacion reproducible: `gpu_selector.py` y los YAML de perfil permiten automatizar la seleccion de configuracion segun la GPU disponible en entornos compartidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo reporta tiempos de inferencia aproximados por modelo en el hardware indicado: FLiTo ~0.2 s, TripoSR <0.5 s y SPAR3D ~0.7 s en H100/A100/G4/L4.

## Requisitos de hardware

- Matriz de compatibilidad documentada por modelo:
  - BLIP-3D: completo a 1024³ en H100/A100/G4; hibrido a 512³ en L4; offload mas SDPA en T4.
  - Apple FLiTo: completo (~0.2 s) en H100/A100/G4/L4; fp16 en T4.
  - TRELLIS.2-4B: 512³/1024³/1536³ en H100; 512³/1024³ en A100; 1024³ en G4; 512³/1024³ en L4; no recomendado en T4 (<24 GB de VRAM).
  - Hunyuan3D 2.1: shape mas PBR paint en H100/A100/G4; shape mas paint con offload secuencial en L4; shape-only con 10 GB en T4.
  - Hi3DGen: completo en H100/A100/G4/L4; fp16 mas SDPA en T4.
  - PartCrafter: 2048 tokens por parte en H100/A100; 1024 tokens por parte en T4.
  - TripoSR: completo en todas las GPU listadas; ~6 GB de VRAM en T4.
  - SPAR3D: completo (~0.7 s) en H100/A100/G4/L4; completo o `--low-vram-mode` en T4.
- GPU recomendadas: H100 y A100 para maxima resolucion y funcionalidad completa; G4 y L4 para uso intermedio; T4 solo con modos degradados u offload.
- Cabe en GPU consumer: no se documenta soporte para GPU consumer (RTX 4090 y similares); la matriz solo cubre GPU de datacenter y Colab.
- Opciones de despliegue: Google Colab con notebooks `.ipynb` incluidos; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos 3D).
- Latencia y throughput: solo se reportan tiempos puntuales de inferencia para FLiTo (~0.2 s), TripoSR (<0.5 s) y SPAR3D (~0.7 s); no hay datos de throughput agregado.

## Comparativa con modelos similares

El repositorio en si no tiene un equivalente directo; se compara a continuacion con los modelos upstream que agrega, que son las alternativas reales de la categoria image-to-3D.

| Modelo | Parametros | Licencia | Hardware minimo documentado | Velocidad reportada |
|---|---|---|---|---|
| TRELLIS.2-4B | 4B | MIT | L4 (512³/1024³); no recomendado en T4 | No disponible |
| Hunyuan3D 2.1 | No disponible | Tencent Hunyuan 3D 2.1 Community (tope 1M MAU; exclusiones territoriales UE/UK/KR) | T4 en modo shape-only (10 GB) | No disponible |
| TripoSR | No disponible | MIT | T4 (~6 GB VRAM) | <0.5 s |
| SPAR3D | No disponible | Stability AI Community (gated) | T4 con `--low-vram-mode` | ~0.7 s |
| Apple FLiTo | No disponible | Apple ML Research (no comercial por defecto; RMBG-2.0 no comercial) | T4 en fp16 | ~0.2 s |
| Hi3DGen | No disponible | MIT / Apache-2.0 | T4 en fp16 + SDPA | No disponible |
| PartCrafter | No disponible | Open-Source (NeurIPS 2025) | T4 (1024 tok/parte) | No disponible |
| BLIP-3D | No disponible | CC BY-NC 4.0 | T4 con offload + SDPA | No disponible |

## Limitaciones y advertencias

- El repositorio no publica pesos propios: la calidad final depende integramente de los modelos upstream, que pueden cambiar o retirarse.
- Licencias heterogeneas y restrictivas: BLIP-3D es CC BY-NC 4.0 (no comercial), Apple FLiTo usa Apple ML Research Model License con verificacion no comercial y su modelo RMBG-2.0 por defecto es no comercial, Hunyuan3D 2.1 impone un tope de 1M usuarios activos mensuales y exclusiones territoriales en UE, Reino Unido y Corea del Sur, y SPAR3D esta gated en Hugging Face con Stability AI Community License. Es obligatorio revisar cada licencia upstream antes de uso comercial.
- La licencia del propio repositorio es `other`, sin texto especifico en la informacion disponible.
- TRELLIS.2-4B no esta recomendado en T4 por requerir mas de 24 GB de VRAM.
- En T4 varios modelos solo funcionan en modos degradados (offload, SDPA, fp16, shape-only o baja resolucion de voxel), lo que reduce la calidad del resultado.
- No hay informacion sobre sesgos, tasas de alucinacion geometrica, idiomas ni evaluaciones cuantitativas de calidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de mantenimiento ni issues publicos.
- No se documenta soporte para GPU consumer, por lo que el despliegue fuera de Colab o de GPU de datacenter no esta verificado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AstiL/open-3d-colab-image-to-3d
- BLIP-3D (upstream): https://huggingface.co/weikaih/BLIP-3D
- Apple FLiTo (upstream): https://huggingface.co/apple/FLiTo
- Microsoft TRELLIS.2-4B (upstream): https://huggingface.co/microsoft/TRELLIS.2-4B
- Tencent Hunyuan3D 2.1 (upstream): https://huggingface.co/tencent/Hunyuan3D-2.1
- Hi3DGen (upstream): https://huggingface.co/Stable-X/Hi3DGen
- PartCrafter (upstream): https://huggingface.co/wgsxm/PartCrafter-Scene
- TripoSR (upstream): https://huggingface.co/stabilityai/TripoSR
- SPAR3D (upstream): https://huggingface.co/stabilityai/stable-point-aware-3d
