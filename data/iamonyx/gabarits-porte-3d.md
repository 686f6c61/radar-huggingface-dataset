# iamonyx/gabarits-porte-3d

## Resumen

`iamonyx/gabarits-porte-3d` no es un modelo de lenguaje ni una red neuronal: es un repositorio de herramientas y documentación para validar modelos 3D de personajes antes de integrarlos en un pipeline de producción. Lo publica el usuario `iamonyx` (el "atelier" mencionado en la model card) y contiene scripts de Blender, especificaciones de medición y guiones de test de armadura (rigging) aplicados al personaje Onyx, usado tanto en Unreal Engine 5 como en renders del taller.

El problema que resuelve es la ausencia de criterios objetivos para aceptar un modelo 3D generado: el repositorio define una "porte 3D" (puerta de validación) con umbrales escritos de antemano —proporciones ≤ 3 %, rasgos ≤ 2 % y colores conformes a la carta de referencia en ΔE— y proporciona el script `mesurer_porte.py` para medir automáticamente un candidato `.glb` en modo headless de Blender.

Es relevante como ejemplo de evaluación reproducible de activos 3D generados: cuantifica desviaciones que la inspección visual no detecta (el primer borrador medido fallaba con −13 % en el ancho de piernas y ΔE 13,5 en color) y documenta un fallo silencioso de skinning por "bone heat" con un repliegue funcional a skinning por envolventes sobre 20 huesos con 0 vértices sin peso. La licencia es MIT para código y documentación; el personaje y sus mallas no se publican.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de scripts de Blender (Python) y documentación de validación de activos 3D |
| Parámetros totales | No disponible (no es un modelo de IA) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Francés (`fr`) en la documentación |
| Licencia | MIT (código y documentación); el personaje Onyx y sus mallas quedan excluidos |
| Formato de pesos | No disponible; los activos de entrada son `.glb` |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni entrenamiento asociado. El repositorio se organiza en cuatro componentes: `mesurer_porte.py`, un script de Blender ejecutado con `blender --background` que mide proporciones normalizadas respecto a la altura total H (ancho de cabeza / H, distancia entre ojos / H, alturas de segmentos), calcula desviaciones porcentuales frente al modelo de referencia de la carta y compara el color medio de zonas del pelaje en ΔE; `FICHE-MESURE-PORTE.md`, que documenta definiciones, constantes, tolerancias y su estado; `MODEL-SHEET-SPEC.md`, que especifica las vistas de referencia del personaje (fronto, perfil, espalda y tres cuartos; busto y cuerpo entero) con encuadres y proporciones en unidades T (altura de cabeza) y reglas de coherencia entre vistas; y `test_armature.py` más `planches.py`, que generan un esqueleto con nomenclatura normalizada (convención VRM más las orejas `onyx_ear.L/R`), aplican skinning, poses testigo y planchas de control.

La innovación técnica destacable es metodológica: la puerta 3D traslada a geometría el enfoque de la "porte de fidélité" de imágenes del repositorio `porte-fidelite`, con umbrales fijados de antemano y medición automatizada en cada iteración. El plan completo de la vía 3D (etapas 0 a 6, de la ficha de modelo al modelo que pasa la puerta estricta) se documenta en el repositorio `documentation-atelier` (`PLAN-VOIE-3D-V1.md`).

## Capacidades

- Medición automatizada de proporciones normalizadas de un modelo 3D candidato en formato `.glb`.
- Cálculo de desviaciones porcentuales frente a un modelo de referencia con umbrales de aceptación definidos (proporciones ≤ 3 %, rasgos ≤ 2 %).
- Comparación de color por zonas de pelaje frente a la carta de referencia mediante ΔE.
- Especificación de vistas de referencia para modelado 3D con proporciones en unidades T y reglas de coherencia.
- Generación de esqueletos con nomenclatura normalizada (convención VRM más `onyx_ear.L/R`).
- Test de skinning mediante poses testigo y planchas de control.
- Ejecución headless de Blender para integrar la validación en un pipeline automatizado.
- Capacidades de generación de texto, razonamiento, código general, visión, tool calling, agentes o multilingüismo: no disponibles (no es un modelo de IA).

## Casos de uso

- Validación de activos 3D antes de publicación: ejecutar `blender --background --python mesurer_porte.py -- --input modele-candidat.glb --outdir mesures/` sobre cada borrador y comparar la ficha de medición con los umbrales de la puerta estricta, evitando aprobar por inspección visual.
- Control de calidad en un pipeline de generación automática de personajes: el script, al no requerir interfaz gráfica, puede lanzarse en CI para rechazar candidatos que superen los umbrales de 3 % en proporciones o 2 % en rasgos.
- Coherencia de color en producciones con carta de personaje: la medición en ΔE permite detectar derivas de color del pelaje entre iteraciones que a simple vista no se aprecian (el borrador inicial registró ΔE 13,5).
- Especificación de referencias para artistas y generadores: `MODEL-SHEET-SPEC.md` fija encuadres, proporciones en unidades T y reglas de coherencia entre frente, perfil, espalda y tres cuartos.
- Prototipado de armaduras (rigging) sobre borradores desechables: `test_armature.py` y `planches.py` generan esqueleto, skinning y poses testigo antes de comprometer el modelo definitivo.
- Selección de técnica de skinning en mallas problemáticas: la documentación registra que el skinning por "bone heat" falla silenciosamente en este tipo de malla y que el repliegue por envolventes sobre 20 huesos dio 0 vértices sin peso.
- Integración entre el pipeline de imágenes y el de geometría: reutilizar el mismo concepto de puerta de calidad que `porte-fidelite` para unificar criterios de aceptación en el taller.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Como datos empíricos de evaluación del propio proceso, la model card consigna: el primer borrador medido fallaba con −13 % en el ancho de piernas y ΔE 13,5 en color; el skinning por envolventes sobre armadura reducida de 20 huesos produjo 0 vértices sin peso.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (no hay inferencia de un modelo de IA).
- GPU recomendadas: no disponible; los scripts se ejecutan en Blender en modo `--background`, sin requisitos de GPU documentados.
- Ejecución en GPU de consumo: no disponible; la medición y los tests de armadura son operaciones de geometría y no dependen de aceleración por GPU según la información publicada.
- Opciones de despliegue: Blender en modo headless (`blender --background --python ...`); el plan de la vía 3D apunta a integrar la puerta en el pipeline del taller documentado en `documentation-atelier`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Herramienta | Tipo | Enfoque de validación | Licencia | Disponibilidad |
|---|---|---|---|---|
| `iamonyx/gabarits-porte-3d` | Scripts de Blender + documentación | Umbrales fijados de antemano: proporciones ≤ 3 %, rasgos ≤ 2 %, color en ΔE; test de armadura | MIT (activos excluidos) | Hugging Face |
| `porte-fidelite` (repositorio del mismo taller) | Validación de imágenes | Puerta de fidelidad de imágenes | No disponible en la información | Mencionado en la model card |
| `documentation-atelier` | Documentación de plan | Plan de la vía 3D, etapas 0 a 6 (`PLAN-VOIE-3D-V1.md`) | No disponible en la información | Mencionado en la model card |
| Herramientas genéricas de validación 3D | No disponible | No disponible en la información | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, código ni imágenes; quien busque un modelo de lenguaje o de visión no encontrará pesos ni pipeline en este repositorio.
- El personaje Onyx, sus vistas de referencia y sus modelos no están publicados y siguen siendo propiedad del taller; el repositorio solo incluye código y documentación bajo MIT.
- Las mallas de prueba de los scripts de armadura no se publican, por lo que la reproducibilidad de los resultados documentados (0 vértices sin peso, fallo de "bone heat") requiere aportar mallas propias.
- Los umbrales de la puerta estricta (≤ 3 % en proporciones, ≤ 2 % en rasgos, color conforme a la carta) están calibrados para el personaje Onyx y su carta de referencia; su transferencia a otros personajes no está documentada.
- El script `mesurer_porte.py` depende de Blender en modo `--background` y de un modelo de referencia para calcular las desviaciones; sin referencia no pueden interpretarse las métricas.
- La documentación está en francés, único idioma declarado en los tags y en la model card.
- La licencia MIT cubre código y documentación; el uso comercial de los scripts parece permitido por la licencia, pero no hay declaración explícita sobre uso comercial en la model card.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, por lo que no existe comunidad de usuarios ni soporte contrastado.

## Enlaces

- [Hugging Face: iamonyx/gabarits-porte-3d](https://huggingface.co/iamonyx/gabarits-porte-3d)
- `FICHE-MESURE-PORTE.md` (referenciado en la model card; ficha de medición de la puerta 3D)
- `MODEL-SHEET-SPEC.md` (referenciado en la model card; especificación de vistas de referencia)
- Repositorio `porte-fidelite` (referenciado en la model card; puerta de fidelidad de imágenes del mismo taller)
- Repositorio `documentation-atelier`, archivo `PLAN-VOIE-3D-V1.md` (referenciado en la model card; plan completo de la vía 3D)
- `LICE​NCE.md` (referenciado en la model card; licencia MIT del código y la documentación)
