# iamonyx/gabarits-porte-3d

## Resumen

`iamonyx/gabarits-porte-3d` no es un modelo de inteligencia artificial, sino un repositorio de codigo y documentacion publicado por el usuario iamonyx. Contiene plantillas de medicion ("gabarits") y scripts de Blender para validar modelos 3D de un personaje ficticio llamado Onyx, la "peluche virtual de Montreal" del proyecto. El objetivo declarado es someter cada iteracion de un modelo 3D candidato a una "puerta" de validacion con umbrales escritos de antemano: proporciones normalizadas, rasgos faciales y color del pelaje.

El repositorio incluye tres piezas principales: `mesurer_porte.py`, un script de Blender en modo sin interfaz que mide proporciones, desviaciones respecto a una carta de referencia y color medio en delta E; `MODEL-SHEET-SPEC.md`, especificacion de vistas de referencia del personaje; y `test_armature.py` junto con `planches.py`, utilidades para probar el rigging o "armature" sobre un borrador desechable. Los umbrales de la puerta estricta son proporciones menores o iguales al 3 %, rasgos menores o iguales al 2 % y colores conformes a la carta.

Su relevancia es limitada fuera del proyecto: no hay pesos, no hay pipeline de inferencia y no se publican los activos del personaje. Es material de referencia para quien disene pipelines de control de calidad geometrico en Blender, no un recurso para desarrolladores que busquen un modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es un conjunto de scripts de Blender y documentacion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | frances (documentacion y codigo) |
| Licencia | MIT (codigo y documentacion); el personaje Onyx y sus modelos no se incluyen y siguen siendo propiedad del taller |
| Formato de pesos | no disponible (entrada: modelos 3D en `.glb`; salida: informes de medicion) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene una red neuronal ni un proceso de entrenamiento. La "arquitectura" tecnica es un pipeline de validacion ejecutado con Blender en modo headless (`blender --background --python mesurer_porte.py`), que carga un modelo candidato en formato `.glb` y calcula metricas geometricas y cromaticas.

Las mediciones se normalizan usando la altura total H como unidad: anchura de cabeza dividida por H, distancia entre ojos dividida por H, alturas de segmentos, etc. Las desviaciones se expresan en porcentaje respecto al modelo de referencia de la carta, y el color se compara en delta E. El autor documenta que el primer borrador medido fallo en la anchura de las piernas (-13 %) y en color (delta E de 13,5), lo que ilustra el proposito del sistema: cuantificar defectos que la inspeccion visual no detecta.

En la parte de rigging, `test_armature.py` genera un esqueleto con nombres normalizados segun la convencion VRM, mas los huesos de orejas `onyx_ear.L` y `onyx_ear.R`, aplica skinning, ejecuta poses de prueba y produce laminas de control. El veredicto registrado es que el skinning por "bone heat" falla de forma silenciosa en este tipo de malla, y que el respaldo adoptado es skinning por envolventes sobre un armature reducido de 20 huesos, con 0 vertices sin peso.

## Capacidades

- Medicion automatizada de proporciones normalizadas de un modelo 3D candidato en `.glb`.
- Calculo de desviaciones porcentuales respecto a un modelo de referencia de la carta.
- Comparacion de color medio por zonas del pelaje en delta E.
- Generacion de informes de medicion en un directorio de salida.
- Especificacion de vistas de referencia del personaje (frontal, perfil, espalda, tres cuartos; busto y cuerpo entero) con encuadres, proporciones en unidades T (altura de cabeza) y reglas de coherencia entre vistas.
- Pruebas de rigging: generacion de esqueleto con convencion VRM, skinning, poses de prueba y laminas de control.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Control de calidad en un pipeline de produccion 3D: integrar `mesurer_porte.py` como paso de CI que rechace automaticamente cualquier modelo `.glb` cuyas proporciones superen el 3 % de desviacion o cuyos rasgos superen el 2 %, evitando revisiones manuales subjetivas.
- Estandarizacion de personajes en una franquicia: usar `MODEL-SHEET-SPEC.md` como contrato de diseno para que distintos artistas o herramientas generativas produzcan modelos coherentes entre si en unidades T.
- Validacion de color en flujos de texturizado: medir el delta E de cada zona del pelaje contra la carta para detectar derivas cromaticas introducidas por cambios de iluminacion, shaders o conversiones de formato.
- Pruebas de rigging antes de invertir en el modelo definitivo: ejecutar `test_armature.py` sobre un borrador desechable para decidir el metodo de skinning (bone heat frente a envolventes) sin comprometer el activo final.
- Generacion de laminas de control para revision humana: `planches.py` produce imagenes de control que acompanan al informe numerico, utiles para que un director de arte confirme visualmente las metricas.
- Reproducibilidad de iteraciones: al fijar umbrales por escrito, cada iteracion del modelo queda auditada con las mismas metricas, lo que permite comparar versiones y justificar decisiones de aceptacion o rechazo.
- Referencia para otros equipos que quieran montar una puerta de validacion geometrica en Blender: los scripts son reutilizables bajo licencia MIT como plantilla para sus propios personajes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato cuantitativo registrado en la model card corresponde a un borrador concreto del proyecto: desviacion de -13 % en la anchura de las piernas y delta E de 13,5 en color, ambos por encima de los umbrales de la puerta estricta. No se trata de un benchmark comparable con otros sistemas.

## Requisitos de hardware

- VRAM: no aplica; no hay inferencia de red neuronal. El recurso necesario es CPU y, opcionalmente, GPU para el renderizado de las laminas de control en Blender.
- GPU recomendadas: no disponible. Cualquier GPU compatible con Blender acelera el renderizado de las planchas de control; el calculo de metricas geometricas y de color es ligero y puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, cualquier GPU capaz de ejecutar Blender, aunque no es un requisito para la medicion.
- Opciones de despliegue: Blender en modo headless (`blender --background --python mesurer_porte.py -- --input modelo-candidato.glb --outdir mesures/`). No aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Dependen del tamano de la malla y de si se renderizan laminas de control.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada alternativas comparables; el repositorio es una utilidad de validacion especifica de un proyecto, no una categoria de modelos con competidores directos.

## Limitaciones y advertencias

- No es un modelo de IA: no debe evaluarse como tal ni esperar capacidades de generacion, razonamiento o inferencia.
- Los activos del personaje Onyx, sus vistas de referencia y sus modelos 3D no se publican; los scripts no son ejecutables de extremo a extremo sin esos ficheros maestros.
- La licencia MIT cubre codigo y documentacion, pero el personaje y sus modelos siguen siendo propiedad del taller, lo que restringe su reutilizacion comercial.
- La documentacion esta integramente en frances y no se ha localizado version en castellano.
- El skinning por "bone heat" falla de forma silenciosa en este tipo de malla segun el propio autor; cualquier pipeline que lo use sin verificacion de vertices sin peso puede producir errores no detectados.
- Los umbrales (3 % en proporciones, 2 % en rasgos) son especificos de la carta de este personaje y no son transferibles sin recalibrar.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, sin senales de mantenimiento comunitario ni de uso extendido.
- No hay evidencia de pruebas con modelos 3D ajenos al proyecto; la robustez de las mediciones fuera de ese dominio es desconocida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/iamonyx/gabarits-porte-3d
- `FICHE-MESURE-PORTE.md` (definiciones de medidas, constantes y tolerancias): referenciado en la model card dentro del repositorio
- `MODEL-SHEET-SPEC.md` (especificacion de vistas de referencia): referenciado en la model card dentro del repositorio
- `mesurer_porte.py`, `test_armature.py`, `planches.py` y `LICENCE.md`: referenciados en la model card dentro del repositorio
- Repositorios citados por el autor: `porte-fidelite` (puerta de fidelidad de imagenes) y `documentation-atelier` (`PLAN-VOIE-3D-V1.md`); no se proporcionan URL directas en la informacion disponible
